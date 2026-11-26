"""List Weather assets from a pinned local Git checkout and verify their metadata."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((SKILL / "references" / "resource-manifest.json").read_text(encoding="utf-8"))
JPEG_SOF = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True
    ).stdout


def image_metadata(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 33 and data[12:16] == b"IHDR":
        return "PNG", *struct.unpack_from(">II", data, 16)
    if data.startswith(b"\xff\xd8"):
        pos = 2
        while pos + 3 < len(data) and data[pos] == 0xFF:
            pos += 1
            if data[pos] == 0xFF:
                continue
            marker = data[pos]
            pos += 1
            if marker in (0xD9, 0xDA):
                break
            size = struct.unpack_from(">H", data, pos)[0]
            if size < 2 or pos + size > len(data):
                break
            if marker in JPEG_SOF and size >= 7:
                height, width = struct.unpack_from(">HH", data, pos + 3)
                return "JPEG", width, height
            pos += size
    raise ValueError("Unrecognized or incomplete image metadata")


def inspect_asset(repo, revision, resource_id):
    entry = MANIFEST["resources"][resource_id]
    relative = entry["path"]
    local = repo / relative
    result = {
        "resource_id": resource_id, "reference_mode": entry["mode"], "path": relative,
        "resource_url": MANIFEST["raw_base_url"] + revision + "/" + relative,
        "generator_delivery": "NOT_SENT",
    }
    try:
        pinned = git(repo, "show", revision + ":" + relative)
        fmt, width, height = image_metadata(pinned)
        if fmt != entry["format"] or not width or not height:
            raise ValueError("Image format or dimensions do not match the manifest")
        local_path = str(local) if local.is_file() and local.read_bytes() == pinned else None
        result.update(
            origin="LOCAL_CHECKOUT" if local_path else "LOCAL_GIT_OBJECT",
            local_path=local_path, sha256=hashlib.sha256(pinned).hexdigest(),
            format=fmt, width=width, height=height, inspection_status="METADATA_ONLY",
        )
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        result.update(inspection_status="UNAVAILABLE", reason=str(exc))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=SKILL.parents[2])
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--role", required=True, choices=MANIFEST["routing"])
    parser.add_argument("--map-mode", choices=MANIFEST["map_modes"])
    parser.add_argument("--no-logo", action="store_true", help="Use only when the user explicitly disables branding")
    parser.add_argument("--ctr-style", action="store_true", help="Include the CTR reference for a non-cover brief that requests it")
    args = parser.parse_args()
    role = MANIFEST["routing"][args.role]
    if role["map_required"] and args.map_mode in (None, "none"):
        parser.error("choose the actual --map-mode: region, province, or both")
    map_mode = args.map_mode or "none"
    try:
        revision = git(args.repo, "rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}").decode().strip()
    except (OSError, subprocess.CalledProcessError):
        parser.exit(2, "Unable to resolve the requested local Git revision. Use an accessible checkout or the skill's manual reference path.\n")

    ids = list(MANIFEST["map_modes"][map_mode])
    if role.get("style_reference") or args.ctr_style:
        ids.insert(0, "CTR_STYLE")
    if not args.no_logo:
        ids.append(role["brand"])
    resources = [inspect_asset(args.repo, revision, resource_id) for resource_id in ids]
    missing = [item["resource_id"] for item in resources if item["inspection_status"] == "UNAVAILABLE"]
    result = {
        "repository": MANIFEST["repository"], "commit_sha": revision, "role": args.role,
        "map_reference_mode": map_mode.upper(), "resources": resources, "missing_resources": missing,
        "brand_mode": "NO_LOGO" if args.no_logo else role["brand"],
        "status": "STOP_IMAGE_GENERATION" if role["brand"] in missing else ("MISSING_REFERENCE" if missing else "METADATA_ONLY"),
    }
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return int(bool(missing))


if __name__ == "__main__":
    sys.exit(main())
