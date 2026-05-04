from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

SLOT_SIZE = 16
SCALE_FACTOR = 3
ASSETS_DIRNAME = "generation_assets"
CRAFTING_TYPES = {"minecraft:crafting_shaped", "minecraft:crafting_shapeless"}
SMITHING_TYPES = {"minecraft:smithing_transform", "minecraft:smithing_trim"}


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as handle:
		return json.load(handle)


def normalize_item_id(entry) -> str | None:
	if entry is None:
		return None
	if isinstance(entry, str):
		if entry.startswith("#"):
			return None
		return entry
	if isinstance(entry, dict):
		if "item" in entry:
			return entry["item"]
		if "id" in entry:
			return entry["id"]
		if "tag" in entry:
			return None
	return None


def split_item_id(item_id: str) -> tuple[str, str]:
	if ":" in item_id:
		namespace, name = item_id.split(":", 1)
		return namespace, name
	return "minecraft", item_id


def resolve_texture_from_model(model_path: Path, assets_root: Path, default_ns: str) -> Path | None:
	if not model_path.is_file():
		return None
	try:
		model = json.loads(model_path.read_text(encoding="utf-8"))
	except json.JSONDecodeError:
		return None
	textures = model.get("textures", {})
	if not isinstance(textures, dict):
		return None
	reference = textures.get("layer0") or textures.get("texture")
	if not reference:
		return None
	if ":" in reference:
		namespace, tex_path = reference.split(":", 1)
	else:
		namespace, tex_path = default_ns, reference
	candidate = assets_root / namespace / "textures" / f"{tex_path}.png"
	if candidate.is_file():
		return candidate
	if not tex_path.startswith("item/") and not tex_path.startswith("block/"):
		for prefix in ("item", "block"):
			candidate = assets_root / namespace / "textures" / prefix / f"{tex_path}.png"
			if candidate.is_file():
				return candidate
	return None


def find_texture_file(item_id: str, vanilla_assets_root: Path, mod_assets_root: Path) -> Path | None:
	namespace, name = split_item_id(item_id)
	roots = [vanilla_assets_root] if namespace == "minecraft" else [mod_assets_root, vanilla_assets_root]
	for root in roots:
		candidate = root / namespace / "textures" / "item" / f"{name}.png"
		if candidate.is_file():
			return candidate
		candidate = root / namespace / "textures" / "block" / f"{name}.png"
		if candidate.is_file():
			return candidate
		model_path = root / namespace / "models" / "item" / f"{name}.json"
		resolved = resolve_texture_from_model(model_path, root, namespace)
		if resolved:
			return resolved
	return None


def build_crafting_slot_map(recipe: dict) -> dict[str, str]:
	slot_map: dict[str, str] = {}
	pattern = recipe.get("pattern", [])
	key = recipe.get("key", {})
	for row in range(3):
		row_str = pattern[row] if row < len(pattern) else ""
		for col in range(3):
			char = row_str[col] if col < len(row_str) else " "
			if char == " ":
				continue
			item_id = normalize_item_id(key.get(char))
			if not item_id:
				continue
			slot_map[str(row * 3 + col)] = item_id
	return slot_map


def build_shapeless_slot_map(recipe: dict) -> dict[str, str]:
	slot_map: dict[str, str] = {}
	ingredients = recipe.get("ingredients", [])
	slot = 0
	for entry in ingredients:
		item_id = normalize_item_id(entry)
		if not item_id:
			continue
		if slot > 8:
			break
		slot_map[str(slot)] = item_id
		slot += 1
	return slot_map


def build_smithing_slot_map(recipe: dict) -> dict[str, str]:
	slot_map: dict[str, str] = {}
	for key in ("template", "base", "addition"):
		item_id = normalize_item_id(recipe.get(key))
		if item_id:
			slot_map[key] = item_id
	return slot_map


def resolve_recipe_scheme(recipe: dict) -> tuple[str, dict[str, str]]:
	recipe_type = recipe.get("type", "")
	if recipe_type in SMITHING_TYPES:
		return "smithing", build_smithing_slot_map(recipe)
	if recipe_type == "minecraft:crafting_shaped" or "pattern" in recipe:
		return "crafting", build_crafting_slot_map(recipe)
	if recipe_type == "minecraft:crafting_shapeless" or "ingredients" in recipe:
		return "crafting", build_shapeless_slot_map(recipe)
	raise ValueError(f"Unsupported recipe type: {recipe_type or 'unknown'}")


def resolve_scheme_assets(script_dir: Path, scheme: str) -> tuple[Path, Path]:
	assets_dir = script_dir / ASSETS_DIRNAME
	background_path = assets_dir / f"{scheme}_background.png"
	slots_path = assets_dir / f"{scheme}_valid_slots.json"
	if scheme == "crafting":
		legacy_background = script_dir / "background.png"
		legacy_slots = script_dir / "valid_slots.json"
		if not background_path.is_file() and legacy_background.is_file():
			background_path = legacy_background
		if not slots_path.is_file() and legacy_slots.is_file():
			slots_path = legacy_slots
	if not background_path.is_file():
		raise FileNotFoundError(f"Missing background image: {background_path}")
	if not slots_path.is_file():
		raise FileNotFoundError(f"Missing slot layout: {slots_path}")
	return background_path, slots_path


def find_repo_root(start: Path) -> Path:
	for parent in (start, *start.parents):
		if (parent / "build.gradle").is_file() or (parent / "settings.gradle").is_file():
			return parent
	if len(start.parents) > 1:
		return start.parents[1]
	return start


def main() -> None:
	script_dir = Path(__file__).resolve().parent
	repo_root = find_repo_root(script_dir)
	recipe_path = script_dir / "recipe.json"
	output_path = script_dir / "output.png"

	vanilla_assets_root = repo_root / "ref-decompiled" / "26.1.2" / "assets" / "assets"
	mod_assets_root = repo_root / "src" / "main" / "resources" / "assets"

	recipe = load_json(recipe_path)
	scheme, slot_map = resolve_recipe_scheme(recipe)
	background_path, slots_path = resolve_scheme_assets(script_dir, scheme)
	slots = load_json(slots_path)

	base = Image.open(background_path).convert("RGBA")

	for slot_key, item_id in slot_map.items():
		if slot_key not in slots:
			print(f"Warning: slot {slot_key} not found in {slots_path.name}")
			continue
		texture_path = find_texture_file(item_id, vanilla_assets_root, mod_assets_root)
		if not texture_path:
			print(f"Warning: texture not found for {item_id}")
			continue
		texture = Image.open(texture_path).convert("RGBA")
		if texture.size != (SLOT_SIZE, SLOT_SIZE):
			texture = texture.resize((SLOT_SIZE, SLOT_SIZE), resample=Image.NEAREST)
		base.paste(texture, tuple(slots[slot_key]), texture)

	result_id = normalize_item_id(recipe.get("result"))
	if result_id and "result" in slots:
		texture_path = find_texture_file(result_id, vanilla_assets_root, mod_assets_root)
		if texture_path:
			texture = Image.open(texture_path).convert("RGBA")
			if texture.size != (SLOT_SIZE, SLOT_SIZE):
				texture = texture.resize((SLOT_SIZE, SLOT_SIZE), resample=Image.NEAREST)
			base.paste(texture, tuple(slots["result"]), texture)
		else:
			print(f"Warning: texture not found for result {result_id}")

	output = base.resize((base.width * SCALE_FACTOR, base.height * SCALE_FACTOR), resample=Image.NEAREST)
	output.save(output_path)
	print(f"Wrote {output_path}")


if __name__ == "__main__":
	main()
