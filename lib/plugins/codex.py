import sys
from pathlib import Path

parent_dir = Path(__file__).parent.parent.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))


from lib.lib import GITHUB_CHECKER_FLAG, Plugin

PREFIX = "rust-v"

PLUGIN = Plugin(
    name="codex",
    cmd="codex",
    repo_name="openai/codex",
    filename_template="codex-{arch}-{platform}.tar.gz",
    platform_map={
        "darwin": "apple-darwin",
        "linux": "unknown-linux-musl",
    },
    bin_path=lambda kwargs: kwargs["filename"].removesuffix(".tar.gz"),
    recover_raw_version=lambda x: f"{PREFIX}{x}",
    normalize_version=lambda x: x.removeprefix(PREFIX),
    release_filter=lambda x: x["tag_name"].startswith(PREFIX) and not x["prerelease"],
    checksum_filename_template=GITHUB_CHECKER_FLAG,
)
