from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).parents[1] / "find_kotlin_extensions.py"
SPEC = importlib.util.spec_from_file_location("find_kotlin_extensions", SCRIPT_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load {SCRIPT_PATH}")
FINDER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = FINDER
SPEC.loader.exec_module(FINDER)


class FindKotlinExtensionsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write(self, relative_path: str, source: str) -> None:
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")

    def test_fully_qualified_query_resolves_imports_without_cross_package_matches(self) -> None:
        self.write(
            "foo/extensions/Foo.kt",
            """package foo.extensions
import foo.Entity
fun Entity.move() {}
""",
        )
        self.write(
            "minecraft/extensions/Minecraft.kt",
            """package minecraft.extensions
import net.minecraft.Entity
fun Entity.move() {}
""",
        )
        self.write(
            "minecraft/extensions/Alias.kt",
            """package minecraft.extensions
import net.minecraft.Entity as MinecraftEntity
fun MinecraftEntity.rotate() {}
""",
        )

        result = FINDER.find_extensions("net.minecraft.Entity", [self.root])

        self.assertEqual({"move", "rotate"}, {match.function for match in result.matches})
        self.assertEqual(2, result.count)
        self.assertEqual(
            {
                str((self.root / "minecraft/extensions/Minecraft.kt").resolve()),
                str((self.root / "minecraft/extensions/Alias.kt").resolve()),
            },
            {match.path for match in result.matches},
        )

    def test_nested_receivers_expand_aliases_and_same_package_names(self) -> None:
        self.write(
            "nested/Alias.kt",
            """package sample
import net.minecraft.Outer as McOuter
fun McOuter.Entity.rotate() {}
""",
        )
        self.write(
            "nested/SamePackage.kt",
            """package net.minecraft
fun Outer.Entity.shift() {}
""",
        )

        result = FINDER.find_extensions("net.minecraft.Outer.Entity", [self.root])

        self.assertEqual({"rotate", "shift"}, {match.function for match in result.matches})

    def test_generic_arguments_and_nullability_are_not_collapsed(self) -> None:
        self.write(
            "util/Collections.kt",
            """package sample.util
fun List<String>.textOnly() {}
fun List<Int>.numberOnly() {}
fun String.nonNullOnly() {}
fun String?.nullable() {}
""",
        )

        generic = FINDER.find_extensions("List<String>", [self.root])
        nullable = FINDER.find_extensions("String?", [self.root])

        self.assertEqual({"textOnly"}, {match.function for match in generic.matches})
        self.assertEqual({"nullable"}, {match.function for match in nullable.matches})

    def test_generic_type_parameters_and_star_projections_match_concrete_queries(self) -> None:
        self.write(
            "util/Generic.kt",
            """package sample.util
fun <T> List<T>.generic() {}
fun List<*>.star() {}
fun List<Int>.numberOnly() {}
fun <T> Pair<T, T>.sameType() {}
""",
        )

        list_result = FINDER.find_extensions("List<String>", [self.root])
        pair_result = FINDER.find_extensions("Pair<String, Int>", [self.root])

        self.assertEqual({"generic", "star"}, {match.function for match in list_result.matches})
        self.assertFalse(pair_result.matches)

    def test_fully_qualified_query_keeps_incompatible_type_parameter_bounds(self) -> None:
        self.write(
            "util/Bounds.kt",
            """package sample.util
fun <T : Number> T.numeric() {}
""",
        )

        string_result = FINDER.find_extensions("kotlin.String", [self.root])
        number_result = FINDER.find_extensions("kotlin.Number", [self.root])

        self.assertFalse(string_result.matches)
        self.assertEqual({"numeric"}, {match.function for match in number_result.matches})

    def test_same_package_type_shadows_kotlin_default_import(self) -> None:
        self.write(
            "sample/LocalString.kt",
            """package sample
class String
fun String.localOnly() {}
""",
        )

        kotlin_result = FINDER.find_extensions("kotlin.String", [self.root])
        local_result = FINDER.find_extensions("sample.String", [self.root])

        self.assertFalse(kotlin_result.matches)
        self.assertEqual({"localOnly"}, {match.function for match in local_result.matches})

    def test_generic_arguments_resolve_explicit_and_aliased_imports(self) -> None:
        self.write(
            "util/ImportedArguments.kt",
            """package sample.util
import foo.Entity
import bar.Entity as BarEntity
fun List<Entity>.fooTarget() {}
fun List<BarEntity>.barTarget() {}
""",
        )

        foo_result = FINDER.find_extensions(
            "kotlin.collections.List<foo.Entity>",
            [self.root],
        )
        bar_result = FINDER.find_extensions(
            "kotlin.collections.List<bar.Entity>",
            [self.root],
        )

        self.assertEqual({"fooTarget"}, {match.function for match in foo_result.matches})
        self.assertEqual({"barTarget"}, {match.function for match in bar_result.matches})

    def test_annotated_type_parameter_is_recognized(self) -> None:
        self.write(
            "AnnotatedParameter.kt",
            """package sample
@Target(AnnotationTarget.TYPE_PARAMETER)
annotation class Mark
fun <@Mark T> List<T>.annotatedParameter() {}
""",
        )

        result = FINDER.find_extensions("List<String>", [self.root])

        self.assertEqual({"annotatedParameter"}, {match.function for match in result.matches})

    def test_type_annotations_do_not_change_receiver_compatibility(self) -> None:
        self.write(
            "Annotated.kt",
            """package sample
annotation class Mark
fun List<@Mark String>.marked() {}
""",
        )

        result = FINDER.find_extensions("List<String>", [self.root])

        self.assertEqual({"marked"}, {match.function for match in result.matches})

    def test_scope_visibility_multiline_generics_and_type_bounds_are_reported(self) -> None:
        self.write(
            "helpers/Extensions.kt",
            """package sample.helpers
import net.minecraft.Entity

private fun Entity.hidden() {}
fun Map<
    String,
    List<Pair<Int, String>>
>.nested() {}
fun <T : Entity> T.bounded() {}

class Scope {
    fun Entity.member() {}
    fun declare() {
        fun Entity.local() {}
    }
}
""",
        )

        entity = FINDER.find_extensions("net.minecraft.Entity", [self.root])
        nested = FINDER.find_extensions(
            "Map<String, List<Pair<Int, String>>>",
            [self.root],
        )

        by_name = {match.function: match for match in entity.matches}
        self.assertEqual("private", by_name["hidden"].visibility)
        self.assertFalse(by_name["hidden"].importable)
        self.assertEqual("type-bound", by_name["bounded"].match_kind)
        self.assertEqual("member", by_name["member"].scope)
        self.assertEqual("local", by_name["local"].scope)
        self.assertEqual({"nested"}, {match.function for match in nested.matches})
        self.assertTrue(nested.matches[0].preferred_package)

    def test_init_and_property_accessor_extensions_are_local(self) -> None:
        self.write(
            "LocalScopes.kt",
            """package sample
class Holder {
    init { fun String.inInit() {} }
    val value get() = run { fun String.inGetter() {}; "" }
}
""",
        )

        result = FINDER.find_extensions("String", [self.root])

        self.assertEqual({"inInit", "inGetter"}, {match.function for match in result.matches})
        self.assertTrue(all(match.scope == "local" for match in result.matches))
        self.assertTrue(all(not match.importable for match in result.matches))

    def test_internal_default_import_and_unicode_identifier_are_reported(self) -> None:
        self.write(
            "Unicode.kt",
            """package sample
internal fun String.移动() {}
""",
        )

        result = FINDER.find_extensions("kotlin.String", [self.root])

        self.assertEqual({"移动"}, {match.function for match in result.matches})
        self.assertEqual("internal", result.matches[0].visibility)
        self.assertTrue(result.matches[0].importable)

    def test_comments_and_strings_are_excluded(self) -> None:
        self.write(
            "Extensions.kt",
            '''package sample
fun String.real() {}
val ignored = "fun String.fromString() {}"
// fun String.fromLineComment() {}
/* fun String.fromBlockComment() {} */
''',
        )

        result = FINDER.find_extensions("String", [self.root])

        self.assertEqual({"real"}, {match.function for match in result.matches})


if __name__ == "__main__":
    unittest.main()
