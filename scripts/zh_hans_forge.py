import locale
from pathlib import Path

from modules import shared

STABLE = "zh-Hans (Stable)"


def is_simplified_chinese():
    try:
        language = locale.getlocale()[0] or ""
    except (ValueError, locale.Error):
        return False
    tag = language.lower().replace("-", "_")
    return tag in ("zh_cn", "zh_sg") or tag.startswith(("zh_hans", "chinese (simplified)"))


def register_translations():
    opts = shared.opts
    labels = getattr(opts, "data_labels", {})
    if "forge_preset" not in labels or "localization" not in labels:
        return

    from modules import localization, script_callbacks

    selected = opts.localization
    # A rebuilt Forge config omits the key. A saved "None" explicitly opts out.
    use_default = "localization" not in opts.data and selected == "None" and is_simplified_chinese()
    if use_default:
        selected = STABLE
    if selected not in (STABLE, "zh-Hans (Testing)"):
        return

    files = localization.localizations.get(selected)
    if not isinstance(files, list) or not files:
        return

    if use_default:
        option = labels["localization"]
        previous = option.default

        def restore_default():
            if option.default == STABLE:
                option.default = previous

        script_callbacks.on_script_unloaded(restore_default)
        option.default = STABLE

    fallback = str(Path(__file__).with_suffix(".json"))
    # Forge merges files in order. Let synced and user translations take priority.
    if fallback not in files:
        files.insert(0, fallback)


register_translations()
