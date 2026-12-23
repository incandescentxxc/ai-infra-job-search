"""Install the per-user Mac review importer. No server, credentials or shell needed."""
from pathlib import Path
import plistlib
import sys

from review import HOME

NAME = "com.infrascout.review-sync"
if __name__ == "__main__":
    if not (HOME/"recipient.key").exists():
        raise SystemExit("Install on the computer holding the review key")
    target = Path.home()/"Library/LaunchAgents"/(NAME+".plist")
    target.parent.mkdir(parents=True, exist_ok=True)
    task = dict(Label=NAME, RunAtLoad=True, StartInterval=3600,
                ProgramArguments=[sys.executable, "-B", str(Path(__file__).resolve().with_name("review_sync.py")), "sync"],
                EnvironmentVariables={"PATH":"/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"},
                StandardOutPath=str(HOME/"sync.log"), StandardErrorPath=str(HOME/"sync.err"))
    if target.exists() and plistlib.loads(target.read_bytes()) != task:
        raise SystemExit("Existing launch agent has different settings")
    target.write_bytes(plistlib.dumps(task))
    print(target)
