# Blockbench MCP Modeling And UV-First Texturing

Use this reference when creating or modifying Minecraft models, UVs, textures, or display transforms in Blockbench. These requirements are hard constraints, including for generated examples and assets. They supplement the resource-isolation and entity-texture rules in `SKILL.md` rather than relaxing them.

## Prioritize The Available Blockbench MCP

- Inspect the Blockbench MCP tools actually exposed in the current session, their descriptions, and input schemas before invoking them. Confirm the target project/model and supported model format from available evidence. Do not infer a callable tool from configuration alone or invent operation names, parameters, or capabilities.
- Use Blockbench MCP first for supported modeling, UV, texture, display-preset, inspection, and export operations. Do not bypass a working, applicable MCP operation merely to generate model JSON with a script or automate the GUI instead.
- If MCP is unavailable or lacks a required operation, report the specific limitation and use only an available, authorized alternative. Never silently claim MCP was used, install a bridge as an unstated prerequisite, or waive UV unwrapping because the preferred tool cannot perform it. If no available path can meet the UV requirement, report the blocker rather than substitute palette-based mapping.

## Mandatory Authoring Order

1. Inspect the model format, geometry, existing textures, UV data, and target texture resolution. For an existing model, preserve valid UVs and unaffected artwork; do not repack the whole atlas merely to edit one part. Keep the workflow within the requested asset scope.
2. Establish the geometry for the affected parts, then unwrap every face that requires texturing into a usable UV layout. Cube/box UV or per-face UV may be used when supported by the actual format, but the face regions must have usable area and a clear correspondence to the model. New or changed geometry must receive a valid unwrap before its texture is painted; an existing valid unwrap need not be discarded and recreated.
3. Inspect the actual UV layout before painting. Use a UV template/overlay when available, or read the face coordinates and texture dimensions to construct an equivalent drawing guide. Identify which UV region belongs to each affected part/face, including its orientation and boundaries. Do not substitute an imagined layout, another model's UVs, or a generic swatch sheet.
4. Paint the model-specific texture against that guide. Place base colors, material boundaries, and any requested surface details inside the corresponding UV regions, respecting face orientation and seams. A face intended to be uniformly colored may remain flat-colored, but must still have a properly unwrapped region painted for that face; this is not permission to collapse it onto a palette texel.
5. If geometry, texture dimensions, or UV placement changes during iteration, update the affected UV layout and its corresponding artwork together, then repeat the relevant correspondence checks. Never move UVs to arbitrary existing color patches merely to avoid repainting.
6. Apply the required display preset and any explicitly requested overrides under Default Display Presets below. Save the editable model and its texture dependencies, and export only the asset formats the task requires. Keep saved UV coordinates, texture dimensions, assignments, display transforms, and exported resource references consistent. Verify from read-back data rather than treating a successful write response as proof of correctness.

## Forbidden Palette-First Shortcut

Never create a palette/swatch texture first and then move, stack, shrink, or collapse model UVs onto its color patches as the texturing workflow. Giving that image a model-specific filename, enlarging the swatches, or calling it an atlas does not satisfy the UV-first requirement. Automatic color-to-face assignment is not a substitute for unwrapping and drawing against the resulting layout.

A palette may be used as a color-selection aid while painting the actual unwrapped regions. Deliberate mirrored or shared regions are not automatically forbidden, but must reflect the intended surface correspondence; they must not disguise palette sampling, replace the unwrap, or bypass `SKILL.md` resource-isolation rules. Do not add artificial detail solely to prove that a texture was painted.

## Default Display Presets

Unless the user explicitly specifies a different presentation, the preset selection is mandatory:

| Asset category | Required display baseline |
| --- | --- |
| Block | The default block preset |
| Weapon | The weapon preset |

- Apply the corresponding baseline when creating the asset's display settings and when modifying GUI, first-person, or other display contexts. A request that merely mentions GUI or first-person rendering does not authorize arbitrary custom rotation, translation, or scale.
- If the user explicitly requests a custom display change, override only the specified contexts/settings and retain the matching preset for the rest, together with any existing user-specified overrides. Do not reset intentional custom settings while making an unrelated geometry or UV edit.
- Inspect the presets actually available in the current Blockbench environment and verify which corresponds to the required category. Use the exposed, documented MCP operation when available. Never guess a preset name/ID or reconstruct preset values from memory; do not substitute a block or generic item preset for the required weapon preset. If the required preset cannot be identified or applied, report the limitation instead of inventing display values.
- Treat these presets as display-transform baselines, not permission to reshape the geometry or remap UVs to compensate for an incorrect display pose. Other asset categories are outside this two-category rule; follow their actual requirements rather than silently assigning them a block or weapon preset.
- Read back the saved display settings and required exports. Verify that they retain the selected preset or its verified equivalent through the target format's supported inheritance, and that every custom deviation is backed by an explicit user requirement. Include GUI and applicable first-person contexts in this check; check other contexts that were changed as well.

## Completion Checks

- Check spatial overlap separately from UVs. For final GeckoLib cube exports run the [model and motion audit](model-audit.md) on the packaged geometry, animation and texture. Where supported and authorized, inspect the [blind sequence and same-camera comparison](animation-sheet.md) before accepting the asset. Include rest, maximum reach, actual hit, recovery, phase change, fall and loop seam where applicable. Check the usual low player angle in addition to front, side and rear. Report skipped tracks, uncovered frames and remaining visual or in-game checks explicitly.

- Confirm that the affected textured faces have valid, non-degenerate UV regions within their assigned texture bounds, with intended orientation and no accidental overlap or stretching. Check the actual model format and saved data rather than assuming one universal UV representation.
- Compare the UV layout/template with the resulting texture: each affected part must map to its intended painted surface region, and the work must not reduce to mapping arbitrary faces onto a prepainted palette. Retain available authoring evidence of the UV-before-paint order; final pixels or a visually acceptable preview alone do not establish how the asset was authored.
- Check texture dimensions, assignments, file references, and consistency between the editable model and required exports. After UV or geometry edits, confirm that no affected face still uses stale artwork or coordinates.
- Check that blocks use the default block preset and weapons use the weapon preset, including the saved/exported GUI and applicable first-person transforms. Verify the scope of explicit overrides; a correct UV layout does not establish correct display settings.
- Inspect available model previews and UV/texture views for seams, unintended mirroring, bleeding, or misplaced detail. Respect `SKILL.md` Verification Scope: a modeling request does not itself delegate client launching or interactive testing. Use permitted saved-data checks and already available evidence; leave undelegated client tests to the user and explicitly report missing visual evidence.
- Report the MCP operations actually used or the fallback limitation, the saved model/texture locations, the selected display preset and explicit overrides, and which UV, texture, display, export, and visual checks were verified. Do not mark the asset complete when its required unwrap, UV-guided texture, or required display preset is missing.
