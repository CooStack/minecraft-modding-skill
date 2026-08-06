from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).parents[1] / "find_callers.py"
SPEC = importlib.util.spec_from_file_location("find_callers", SCRIPT_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load {SCRIPT_PATH}")
FINDER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = FINDER
SPEC.loader.exec_module(FINDER)


class FindCallersTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self._write_fixtures()

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write(self, relative_path: str, source: str) -> None:
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")

    def _write_fixtures(self) -> None:
        self.write(
            "alpha/api/Action.java",
            """package alpha.api;
public interface Action<T> {
    @Deprecated
    <U> void doSth(U value);
    static void doSth() {}
}
""",
        )
        self.write(
            "alpha/impl/ActionImpl.java",
            """package alpha.impl;
import alpha.api.Action;
public class ActionImpl implements Action<String> {
    @Override public <U> void doSth(U value) {}
}
""",
        )
        self.write(
            "alpha/use/Runner.java",
            """package alpha.use;
import alpha.api.Action;
import alpha.impl.ActionImpl;
class Runner {
    void run(Action<String> action, ActionImpl impl) {
        Action.doSth();
        action.doSth("interface");
        impl.<String>doSth("implementation");
        String ignored = "action.doSth()";
        // action.doSth("comment");
        /* impl.doSth("comment"); */
    }
}
""",
        )
        self.write(
            "beta/api/Action.java",
            """package beta.api;
public interface Action<T> {
    <U> void doSth(U value);
    static void doSth() {}
}
""",
        )
        self.write(
            "beta/impl/ActionImpl.java",
            """package beta.impl;
import beta.api.Action;
class ActionImpl implements Action<String> {
    public <U> void doSth(U value) {}
}
""",
        )
        self.write(
            "beta/use/Runner.java",
            """package beta.use;
import beta.api.Action;
import beta.impl.ActionImpl;
class Runner {
    void run(Action<String> action, ActionImpl impl) {
        Action.doSth();
        action.doSth("unrelated");
        impl.doSth("unrelated");
    }
}
""",
        )
        self.write(
            "kalpha/api/KAction.kt",
            """package kalpha.api
interface KAction<T> {
    @Deprecated("fixture")
    fun <U> doSth(value: U)
}
""",
        )
        self.write(
            "kalpha/impl/KActionImpl.kt",
            """package kalpha.impl
import kalpha.api.KAction
class KActionImpl : KAction<String> {
    override fun <U> doSth(value: U) {}
}
""",
        )
        self.write(
            "kalpha/use/KRunner.kt",
            """package kalpha.use
import kalpha.api.KAction
import kalpha.impl.KActionImpl
class KRunner {
    fun run(action: KAction<String>, impl: KActionImpl) {
        action.doSth<String>("interface")
        impl.doSth<String>("implementation")
        val ignored = "action.doSth()"
        // action.doSth("comment")
    }
}
""",
        )

    def test_same_names_require_owner_and_exclude_unrelated_packages(self) -> None:
        with self.assertRaises(FINDER.TargetResolutionError):
            FINDER.find_callers("doSth", [self.root])

        result = FINDER.find_callers("alpha.api.Action#doSth", [self.root])

        self.assertEqual(3, result.count)
        self.assertTrue(all("beta" not in match.path for match in result.matches))
        self.assertEqual(
            {"alpha.api.Action", "alpha.impl.ActionImpl"},
            {match.receiver_type for match in result.matches},
        )

    def test_interface_query_reports_implementations_and_call_positions(self) -> None:
        result = FINDER.find_callers("alpha.api.Action#doSth", [self.root])

        self.assertEqual(
            {"alpha.impl.ActionImpl"},
            {implementation.owner for implementation in result.implementations},
        )
        self.assertTrue(
            all(implementation.method_line is not None for implementation in result.implementations)
        )
        self.assertEqual({6, 7, 8}, {match.line for match in result.matches})

    def test_comments_and_strings_are_excluded(self) -> None:
        result = FINDER.find_callers("alpha.api.Action#doSth", [self.root])

        self.assertFalse(any("ignored" in match.text for match in result.matches))
        self.assertFalse(any("comment" in match.text for match in result.matches))
        self.assertFalse(result.unresolved_candidates)

    def test_annotations_and_generic_java_and_kotlin_calls_are_indexed(self) -> None:
        java_result = FINDER.find_callers("alpha.api.Action#doSth", [self.root])
        kotlin_result = FINDER.find_callers("kalpha.api.KAction#doSth", [self.root])

        self.assertTrue(any("<String>doSth" in match.text for match in java_result.matches))
        self.assertEqual(
            {"kalpha.impl.KActionImpl"},
            {implementation.owner for implementation in kotlin_result.implementations},
        )
        self.assertEqual(2, kotlin_result.count)
        self.assertTrue(
            all("doSth<String>" in match.text for match in kotlin_result.matches)
        )

    def test_closed_block_local_does_not_shadow_field(self) -> None:
        self.write(
            "scope/a/Service.java",
            "package scope.a; public class Service { public void run() {} }",
        )
        self.write(
            "scope/b/Service.java",
            "package scope.b; public class Service { public void run() {} }",
        )
        self.write(
            "scope/Caller.java",
            """package scope;
class Caller {
    scope.a.Service service;
    void use() {
        {
            scope.b.Service service = new scope.b.Service();
            service.run();
        }
        service.run();
    }
}
""",
        )

        outer = FINDER.find_callers("scope.a.Service#run", [self.root])
        inner = FINDER.find_callers("scope.b.Service#run", [self.root])

        self.assertEqual({9}, {match.line for match in outer.matches})
        self.assertEqual({7}, {match.line for match in inner.matches})

    def test_java_and_kotlin_generic_bounds_resolve_receiver(self) -> None:
        self.write(
            "bounds/api/Api.java",
            "package bounds.api; public interface Api { void run(); }",
        )
        self.write(
            "bounds/JavaCaller.java",
            """package bounds;
import bounds.api.Api;
class JavaCaller {
    <T extends Api> void use(T value) { value.run(); }
}
""",
        )
        self.write(
            "bounds/KotlinCaller.kt",
            """package bounds
import bounds.api.Api
fun <T : Api> use(value: T) { value.run() }
""",
        )

        result = FINDER.find_callers("bounds.api.Api#run", [self.root])

        self.assertEqual(2, result.count)
        self.assertEqual({"java", "kotlin"}, {match.language for match in result.matches})

    def test_unrelated_same_arity_overload_is_unresolved(self) -> None:
        self.write(
            "overload/Api.java",
            """package overload;
interface Api { default void run(String value) {} }
class Impl implements Api { public void run(int value) {} }
class Caller { void use(Impl impl) { impl.run(1); } }
""",
        )

        result = FINDER.find_callers("overload.Api#run", [self.root])

        self.assertFalse(result.matches)
        self.assertEqual(1, len(result.unresolved_candidates))
        self.assertEqual(
            {"overload.Impl"},
            {implementation.owner for implementation in result.implementations},
        )
        self.assertIsNone(result.implementations[0].method_line)

    def test_nested_annotation_arguments_do_not_hide_variable_type(self) -> None:
        self.write(
            "annotations/Api.java",
            "package annotations; interface Api { void run(); }",
        )
        self.write(
            "annotations/Caller.java",
            """package annotations;
class Caller {
    @Outer(inner = @Inner(flag = true), flag = true) Api value;
    void use() { value.run(); }
}
""",
        )

        result = FINDER.find_callers("annotations.Api#run", [self.root])

        self.assertEqual(1, result.count)
        self.assertFalse(result.unresolved_candidates)

    def test_plain_output_lists_implementation_when_there_are_no_calls(self) -> None:
        self.write(
            "empty/Api.java",
            "package empty; interface Api { void run(); }",
        )
        self.write(
            "empty/Impl.java",
            "package empty; class Impl implements Api { public void run() {} }",
        )

        completed = subprocess.run(
            [
                sys.executable,
                "-B",
                "-X",
                "utf8",
                str(SCRIPT_PATH),
                "empty.Api#run",
                "--root",
                str(self.root),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertIn("implements empty.Impl", completed.stdout)
        self.assertIn("0 call sites", completed.stdout)


if __name__ == "__main__":
    unittest.main()
