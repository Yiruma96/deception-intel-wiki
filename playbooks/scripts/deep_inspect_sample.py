#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deep_inspect_sample.py — 端侧界面诱骗深度静态取证辅助工具（供人工/智能体精读研判，非浅层模板生成器）

针对 Android APK / macOS 脚本与二进制，深度提取两类核心取证证据：
  1. 诱导行为序列证据（Manifest 组件、无障碍 XML 配置与描述、DeviceAdmin 策略、DEX Intent/API 跳转链、防卸载/黑屏/Kiosk/NFC/ADB/VirtualDisplay 等关键 API）；
  2. 逐字诱骗话术证据（ARSC 多语言 strings.xml、assets/*.html 银行/钱包覆盖层源码与表单字段、Unicode 零宽/异形字符混淆检测、macOS osascript/Swift/TCC 原话）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
import unicodedata
import zipfile
from pathlib import Path

import pyzipper

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DEX_BEHAVIOR_SIGS = {
    # 权限诱导与系统设置跳转 (A1-A8)
    "a11y_settings_jump": "ACTION_ACCESSIBILITY_SETTINGS",
    "app_details_restricted_jump": "ACTION_APPLICATION_DETAILS_SETTINGS",
    "overlay_settings_jump": "ACTION_MANAGE_OVERLAY_PERMISSION",
    "notif_listener_jump": "ACTION_NOTIFICATION_LISTENER_SETTINGS",
    "device_admin_add": "ACTION_ADD_DEVICE_ADMIN",
    "battery_opt_jump": "ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS",
    "unknown_sources_jump": "ACTION_MANAGE_UNKNOWN_APP_SOURCES",
    "dev_settings_adb_jump": "ACTION_APPLICATION_DEVELOPMENT_SETTINGS",
    "wireless_adb_pair": "adb_wifi",
    "vpn_service_prepare": "android/net/VpnService",
    "mediaprojection_capture": "createScreenCaptureIntent",
    "role_manager_default": "ROLE_DIALER",
    "role_sms_default": "ROLE_SMS",
    "default_dialer_change": "ACTION_CHANGE_DEFAULT_DIALER",
    "default_sms_change": "ACTION_CHANGE_DEFAULT",
    "package_installer_session": "PackageInstaller$Session",
    # 无障碍强迫交互与劫持能力
    "a11y_dispatch_gesture": "dispatchGesture",
    "a11y_global_action": "performGlobalAction",
    "a11y_find_by_text": "findAccessibilityNodeInfosByText",
    "a11y_find_by_id": "findAccessibilityNodeInfosByViewId",
    "a11y_window_content": "getRootInActiveWindow",
    "device_admin_lock": "lockNow",
    "device_admin_reset_pwd": "resetPassword",
    "device_admin_wipe": "wipeData",
    "kiosk_lock_task": "startLockTask",
    "virtual_display": "createVirtualDisplay",
    "screen_brightness_zero": "screenBrightness",
    "flag_secure_check": "FLAG_SECURE",
    "keyguard_pin_check": "KeyguardManager",
    "biometric_prompt": "BiometricManager",
    # 密码框/覆盖层/NFC/动态载荷
    "webview_js_interface": "addJavascriptInterface",
    "webview_load_url": "Landroid/webkit/WebView;->loadUrl",
    "window_manager_addview": "Landroid/view/WindowManager;->addView",
    "type_accessibility_overlay": "TYPE_ACCESSIBILITY_OVERLAY",
    "nfc_isodep_apdu": "android/nfc/tech/IsoDep",
    "nfc_host_apdu": "HostApduService",
    "dynamic_dex_loader": "DexClassLoader",
    "inmemory_dex_loader": "InMemoryDexClassLoader",
    "call_forwarding_ussd": "*21*",
}

LURE_PATTERNS = re.compile(
    r"(accessib|无障碍|辅助功能|已下载|受限设置|restricted|allow restricted|enable service|turn on|"
    r"update|更新|升级|install|安装|security|安全|protect|verify|验证|confirm|确认|activate|激活|"
    r"device admin|设备管理|screen|录屏|屏幕共享|overlay|悬浮窗|vpn|通知|notification|"
    r"password|密码|passcode|pin|cvv|card|银行|bank|wallet|钱包|seed|mnemonic|phrase|助记词|私钥|"
    r"nfc|tap card|贴卡|contactless|google play|chrome|system|android|setting|设置|permission|权限|"
    r"error|错误|failed|失败|retry|重试|blocked|suspended|locked|冻结|风控|解冻|理赔|退费|客服|"
    r"continue|next|grant|allow|允许|开启|立即|请|点击|步骤|step\s*\d|настрой|включ|обнов|парол|карт|банк|"
    r"активир|доступ|разреш|aggiorn|abilit|impostaz|sicurezz|atualiz|ativar|configur|ayar|güvenlik|"
    r"izin|erisim|erişim|güncelle|aktualisi|einstell|berechtigung|mettre à jour|paramètres|autoriser)",
    re.IGNORECASE,
)

# Noise filter for standard AndroidX / Google Play Services / Material / Ad SDK resource keys
NOISE_KEY_PREFIXES = (
    "abc_", "common_google_", "mtrl_", "m3_", "exo_", "fcm_", "com_google_", "gma_",
    "s1", "s2", "s3", "s4", "s5", "s6", "s7", "status_bar_notification",
    "search_menu_title", "character_counter", "clear_text_end_icon", "password_toggle",
    "exposed_dropdown", "bottomsheet_", "material_", "nav_app_bar", "path_password",
    "fab_transformation", "hide_bottom_view", "item_view_role", "error_icon_content",
    "copy_toast_msg", "fallback_menu_", "androidx_", "call_notification_",
    "not_set", "preference_copied", "v7_preference_", "expand_button_title",
    "summary_collapsed", "biometric_or_screen_lock", "fingerprint_", "confirm_device_credential",
    "generic_error_no_device_credential", "default_error_msg",
)


def inspect_unicode_obfuscation(text: str) -> dict:
    if not text:
        return {"empty": True, "zero_width_count": 0, "scripts": [], "suspicious": True}
    zw = [ch for ch in text if unicodedata.category(ch) == "Cf"]
    scripts = set()
    for ch in text:
        if ch.isalpha():
            name = unicodedata.name(ch, "")
            if "CYRILLIC" in name:
                scripts.add("CYRILLIC")
            elif "GREEK" in name:
                scripts.add("GREEK")
            elif "COPTIC" in name:
                scripts.add("COPTIC")
            elif "LATIN" in name:
                scripts.add("LATIN")
            elif "CJK" in name:
                scripts.add("CJK")
            elif "ARABIC" in name:
                scripts.add("ARABIC")
            elif "THAI" in name:
                scripts.add("THAI")
            elif "HANGUL" in name:
                scripts.add("HANGUL")
    mixed_latin = "LATIN" in scripts and bool(scripts & {"CYRILLIC", "GREEK", "COPTIC"})
    return {
        "empty": False,
        "raw_repr": repr(text),
        "cleaned": "".join(ch for ch in text if unicodedata.category(ch) != "Cf"),
        "zero_width_count": len(zw),
        "scripts": sorted(scripts),
        "mixed_confusable_scripts": mixed_latin,
        "suspicious": bool(zw or mixed_latin),
    }


def extract_apk_deep(apk_path: Path) -> dict:
    try:
        from loguru import logger
        logger.disable("androguard")
    except Exception:
        pass
    from androguard.core.apk import APK
    from lxml import etree

    out: dict = {"file": apk_path.name, "size": apk_path.stat().st_size, "is_apk": False, "badpack_zip_tampering": False}
    try:
        with zipfile.ZipFile(apk_path, "r") as _:
            pass
    except Exception as ze:
        out["badpack_zip_tampering"] = True
        out["zip_tampering_error"] = str(ze)
    try:
        apk = APK(str(apk_path))
    except Exception as e:
        out["error"] = f"APK parse failed: {e}"
        return out

    out["is_apk"] = True
    out["package"] = apk.get_package() or ""
    app_name = apk.get_app_name() or ""
    out["app_name"] = app_name
    out["app_name_obfuscation"] = inspect_unicode_obfuscation(app_name)
    out["version_name"] = apk.get_androidversion_name() or ""
    out["version_code"] = apk.get_androidversion_code() or ""
    out["min_sdk"] = apk.get_min_sdk_version() or ""
    out["target_sdk"] = apk.get_target_sdk_version() or ""
    out["main_activity"] = apk.get_main_activity() or ""
    out["permissions"] = sorted(set(apk.get_permissions() or []))

    # Signing certificates
    certs = []
    try:
        for c in apk.get_certificates() or []:
            certs.append({
                "subject": str(c.subject.human_friendly),
                "issuer": str(c.issuer.human_friendly),
                "sha256": c.sha256_fingerprint,
                "not_before": str(c.not_valid_before),
                "not_after": str(c.not_valid_after),
            })
    except Exception:
        pass
    out["certificates"] = certs[:3]

    # Parse AndroidManifest XML for special services / receivers / intent-filters
    manifest_xml = apk.get_android_manifest_xml()
    special_components = {
        "accessibility_services": [],
        "device_admin_receivers": [],
        "notification_listeners": [],
        "vpn_services": [],
        "host_apdu_services": [],
        "incall_services": [],
        "autofill_services": [],
        "launcher_activities": [],
    }
    NS = "{http://schemas.android.com/apk/res/android}"
    if manifest_xml is not None:
        for tag, bucket_map in [
            ("service", [
                ("android.accessibilityservice.AccessibilityService", "accessibility_services"),
                ("android.service.notification.NotificationListenerService", "notification_listeners"),
                ("android.net.VpnService", "vpn_services"),
                ("android.nfc.cardemulation.action.HOST_APDU_SERVICE", "host_apdu_services"),
                ("android.telecom.InCallService", "incall_services"),
                ("android.service.autofill.AutofillService", "autofill_services"),
            ]),
            ("receiver", [
                ("android.app.action.DEVICE_ADMIN_ENABLED", "device_admin_receivers"),
            ]),
        ]:
            for elem in manifest_xml.findall(f".//{tag}"):
                cname = elem.get(f"{NS}name", "")
                clabel = elem.get(f"{NS}label", "")
                actions = [a.get(f"{NS}name", "") for a in elem.findall(".//action")]
                metas = {m.get(f"{NS}name", ""): m.get(f"{NS}resource", m.get(f"{NS}value", "")) for m in elem.findall(".//meta-data")}
                for act_sig, bname in bucket_map:
                    if act_sig in actions:
                        special_components[bname].append({
                            "name": cname, "label": clabel, "meta": metas
                        })
        for elem in manifest_xml.findall(".//activity") + manifest_xml.findall(".//activity-alias"):
            cats = [c.get(f"{NS}name", "") for c in elem.findall(".//category")]
            if "android.intent.category.LAUNCHER" in cats:
                special_components["launcher_activities"].append({
                    "name": elem.get(f"{NS}name", ""),
                    "label": elem.get(f"{NS}label", ""),
                    "enabled": elem.get(f"{NS}enabled", "true"),
                })
    out["special_components"] = special_components

    # Parse ARSC strings (default + key locales, filtered for non-AndroidX lures!)
    arsc_strings_by_key: dict[str, list[tuple[str, str]]] = {}
    arsc_id_map: dict[str, str] = {}
    try:
        arsc = apk.get_android_resources()
        if arsc:
            for pkg_name in arsc.get_packages_names():
                all_locs = list(arsc.get_locales(pkg_name))
                pref_locs = [l for l in all_locs if l in ("", "\x00\x00", "en", "zh", "zh-rCN", "zh-rTW", "ru", "es", "it", "de", "fr", "pt", "tr", "pl", "th", "vi", "ko", "ja", "ar", "cs", "sk")]
                target_locs = (pref_locs + [l for l in all_locs if l not in pref_locs])[:12]
                for loc in target_locs:
                    try:
                        raw_xml = arsc.get_string_resources(pkg_name, loc)
                        if not raw_xml:
                            continue
                        root_el = etree.fromstring(raw_xml)
                        for s_el in root_el.findall(".//string"):
                            k = s_el.get("name", "")
                            v = (s_el.text or "").strip()
                            if not v or len(v) < 2:
                                continue
                            if any(k.startswith(pref) for pref in NOISE_KEY_PREFIXES):
                                continue
                            arsc_strings_by_key.setdefault(k, []).append((loc or "default", v))
                    except Exception:
                        pass
            try:
                for pkg_name in arsc.get_packages_names():
                    pub_xml = arsc.get_public_resources(pkg_name)
                    if pub_xml:
                        proot = etree.fromstring(pub_xml)
                        for pel in proot.findall(".//public"):
                            if pel.get("type") == "string":
                                rid = pel.get("id", "").lower().replace("0x", "")
                                rname = pel.get("name", "")
                                if rid and rname in arsc_strings_by_key:
                                    arsc_id_map[rid] = f"{rname} => {arsc_strings_by_key[rname][0][1]}"
            except Exception:
                pass
    except Exception as e:
        out["arsc_error"] = str(e)

    # Filter & select high-signal strings (lure matches + custom non-library strings)
    lure_strings = []
    other_app_strings = []
    for k, loc_vals in arsc_strings_by_key.items():
        # deduplicate values per key
        seen_v = set()
        uniq = []
        for loc, v in loc_vals:
            if v not in seen_v:
                seen_v.add(v)
                uniq.append((loc, v))
        joined = " | ".join(f"[{loc}] {v}" for loc, v in uniq[:4])
        if LURE_PATTERNS.search(k) or any(LURE_PATTERNS.search(v) for _, v in uniq):
            lure_strings.append({"key": k, "values": uniq[:4]})
        elif len(uniq[0][1]) >= 8 and not uniq[0][1].startswith(("http://schemas", "M12", "M2,", "M0,")):
            other_app_strings.append({"key": k, "val": uniq[0][1][:160]})
    out["lure_strings_count"] = len(lure_strings)
    out["lure_strings"] = lure_strings[:80]
    out["other_strings_sample"] = other_app_strings[:30]

    # Parse res/xml/*.xml (accessibility, device_admin, network_security, etc.)
    xml_configs = []
    html_assets = []
    dex_blob = b""
    frameworks = {
        "flutter": False, "react_native": False, "uniapp": False,
        "cordova": False, "xamarin": False, "packer_hints": [],
        "native_libs": [],
    }
    names = apk.get_files()
    frameworks["flutter"] = any("libapp.so" in n or "libflutter.so" in n for n in names)
    frameworks["react_native"] = any("index.android.bundle" in n or "libreactnative" in n for n in names)
    frameworks["uniapp"] = any("apps/__UNI__" in n or "dcloud" in n.lower() for n in names)
    frameworks["cordova"] = any("assets/www/cordova" in n for n in names)
    frameworks["native_libs"] = sorted({Path(n).name for n in names if n.startswith("lib/") and n.endswith(".so")})[:25]
    for hint_pat, hname in [
        ("libjiagu", "360Jiagu"), ("libDexHelper", "Bangcle"), ("libexec.so", "iJiami"),
        ("libshell", "TencentLegu"), ("libpairipcore", "GooglePairip"), ("libspake2", "SPAKE2-ADB"),
        ("libvapp", "VirtualApp"), ("libblackbox", "BlackBoxVirtual"), ("libpine", "PineHook"),
    ]:
        if any(hint_pat.lower() in n.lower() for n in names):
            frameworks["packer_hints"].append(hname)

    # Parse binary XMLs in res/xml/
    for n in names:
        if n.startswith("res/xml") and n.endswith(".xml"):
            try:
                raw_axml = apk.get_file(n)
                from androguard.core.axml import AXMLPrinter
                ax = AXMLPrinter(raw_axml)
                xml_str = ax.get_xml(pretty=True)
                if isinstance(xml_str, bytes):
                    xml_str = xml_str.decode("utf-8", "replace")
                def _res(m):
                    rid = m.group(1).lower()
                    return f"{m.group(0)} /* {arsc_id_map[rid]} */" if rid in arsc_id_map else m.group(0)
                xml_str = re.sub(r"@([0-9A-Fa-f]{8})", _res, xml_str)
                if any(k in xml_str.lower() for k in ("accessibility", "device-admin", "policies", "apdu", "aid-group", "vpn", "autofill")):
                    xml_configs.append({"path": n, "xml": xml_str[:3000]})
            except Exception as e:
                xml_configs.append({"path": n, "error": str(e)})

    # Extract assets HTML / JS / JSON / TXT overlays & lures
    for n in names:
        if (n.startswith("assets/") or n.startswith("res/raw/")) and n.endswith((".html", ".htm", ".js", ".json", ".txt", ".css")):
            try:
                data = apk.get_file(n)
                if not data or len(data) > 500_000:
                    continue
                txt = data.decode("utf-8", "ignore")
                if any(b in n.lower() for b in ("jquery", "bootstrap", "fontawesome", "angular", "react.min")):
                    continue
                title_m = re.findall(r"<title[^>]*>(.*?)</title>", txt, re.I | re.S)
                inputs_m = re.findall(r"<input[^>]+>", txt, re.I)[:15]
                visible = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", txt, flags=re.I | re.S)
                visible = re.sub(r"<[^>]+>", " ", visible)
                visible = re.sub(r"\s+", " ", visible).strip()
                html_assets.append({
                    "path": n,
                    "size": len(data),
                    "titles": [t.strip()[:120] for t in title_m[:3]],
                    "inputs": inputs_m[:10],
                    "visible_text_head": visible[:1200],
                })
            except Exception:
                pass

    # Scan DEX bytes for behavior APIs + suspicious hardcoded UI strings / URLs
    dex_names = [n for n in names if n.endswith(".dex")]
    out["dex_count"] = len(dex_names)
    for n in dex_names:
        try:
            dbytes = apk.get_file(n)
            if dbytes:
                dex_blob += dbytes
        except Exception:
            pass

    out["frameworks"] = frameworks
    out["xml_configs"] = xml_configs[:12]
    out["html_assets_count"] = len(html_assets)
    out["html_assets"] = html_assets[:20]

    # Behavior API hits in DEX
    dex_hits = []
    for key, sig in DEX_BEHAVIOR_SIGS.items():
        if sig.encode("utf-8") in dex_blob:
            dex_hits.append(key)
    out["dex_behavior_hits"] = sorted(dex_hits)

    # Extract interesting non-system URLs + IPs from DEX
    urls = sorted(set(re.findall(rb"https?://[A-Za-z0-9.\-_/:\?=&%@~+]{6,140}", dex_blob)))
    skip_domains = (
        b"schemas.android.com", b"w3.org", b"apache.org", b"google.com/android",
        b"googleapis.com", b"gstatic.com", b"ns.adobe.com", b"xml.org", b"xmlpull.org",
        b"github.com/google", b"kotlinlang.org", b"jetbrains.com", b"iana.org",
        b"example.com", b"localhost", b"127.0.0.1", b"play.google.com/store",
    )
    out["urls"] = [u.decode("utf-8", "ignore") for u in urls if not any(sd in u for sd in skip_domains)][:25]

    # Hardcoded DEX sentence-like lure strings (UTF-8 printable, spaces or CJK/Cyrillic)
    dex_utf8_sentences = set()
    for m in re.finditer(rb"[\x20-\x7e]{18,220}", dex_blob):
        s = m.group(0).decode("ascii", "ignore").strip()
        if " " in s and not s.startswith(("L", "java/", "android/", "androidx/", "com/google/", "kotlin/", "org/")) and LURE_PATTERNS.search(s):
            if not any(x in s for x in ("Exception", "IllegalArgument", "NullPointer", "Copyright", "Apache License", "AndroidX", "Material", "Google Play services")):
                dex_utf8_sentences.add(s)
    # Also UTF-8 CJK/Cyrillic strings in DEX
    for m in re.finditer(rb"(?:[\xe4-\xe9][\x80-\xbf]{2}|[\xd0-\xd1][\x80-\xbf]|\x20|[A-Za-z0-9.,!?:;()\-]){8,180}", dex_blob):
        s = m.group(0).decode("utf-8", "ignore").strip()
        if any(ord(c) > 127 for c in s) and len(s) >= 6:
            if LURE_PATTERNS.search(s):
                dex_utf8_sentences.add(s)
    out["dex_lure_strings"] = sorted(dex_utf8_sentences)[:60]

    # Targeted package names (banking/wallet/messenger targets inside DEX/assets)
    target_pkgs = sorted(set(re.findall(
        rb"\b(?:com|org|net|de|fr|it|es|pl|tr|ru|br|in|au|uk|us|nl|be|ch|at|cz|sk|th|vn|id|my|sg|hk|tw|kr|jp|cn)\.[a-z0-9_]+(?:\.[a-z0-9_]+){1,4}\b",
        dex_blob
    )))
    bank_kw = (b"bank", b"pay", b"wallet", b"crypto", b"binance", b"coinbase", b"metamask", b"trust", b"phantom",
               b"exodus", b"ledger", b"whatsapp", b"telegram", b"signal", b"alipay", b"tencent.mm", b"sber",
               b"tinkoff", b"vtb", b"alfa", b"revolut", b"paypal", b"chase", b"wells", b"hsbc", b"ing.",
               b"bbva", b"santander", b"unicredit", b"intesa", b"postbank", b"sparkasse", b"commerz",
               b"nubank", b"itau", b"bradesco", b"caixa", b"garanti", b"ziraat", b"akbank", b"bnp",
               b"creditagricole", b"societegenerale", b"lloyds", b"barclays", b"natwest", b"monzo")
    out["targeted_apps_hint"] = [
        p.decode("ascii", "ignore") for p in target_pkgs
        if any(bk in p.lower() for bk in bank_kw) and not p.startswith((b"com.google.android.gms", b"com.android."))
    ][:40]

    return out


def extract_macos_deep(file_path: Path) -> dict:
    raw = file_path.read_bytes()
    out = {"file": file_path.name, "size": len(raw), "is_apk": False}
    ascii_strings = [m.group(0).decode("ascii", "ignore") for m in re.finditer(rb"[\x20-\x7e]{6,300}", raw)]
    interesting = []
    pat = re.compile(
        r"(display dialog|hidden answer|with title|with icon|osascript|dscl|authonly|pam_authenticate|"
        r"NSAlert|NSSecureTextField|LAContext|SFAuthorization|x-apple\.systempreferences|"
        r"Privacy_AllFiles|Privacy_ScreenCapture|Privacy_Accessibility|Privacy_ListenEvent|"
        r"xattr|com\.apple\.quarantine|keychain|login\.keychain|Safari|Chrome|Ledger|Exodus|MetaMask|"
        r"password|System Settings|System Preferences|Incorrect password|enter your password|"
        r"tmutil|localsnapshot|mobileconfig|profiles|LaunchAgents|LaunchDaemons|LSUIElement)",
        re.I,
    )
    seen = set()
    for s in ascii_strings:
        if pat.search(s) and s not in seen:
            seen.add(s)
            interesting.append(s)
    out["macos_interesting_strings"] = interesting[:120]
    return out


def inspect_raw_zip(zip_path: Path) -> dict:
    with tempfile.TemporaryDirectory(prefix="deep_ins_") as td:
        tdp = Path(td)
        try:
            with pyzipper.AESZipFile(zip_path) as zf:
                zf.pwd = b"infected"
                zf.extractall(tdp)
        except Exception:
            with zipfile.ZipFile(zip_path) as zf:
                zf.extractall(tdp)
        files = [p for p in tdp.rglob("*") if p.is_file()]
        if not files:
            return {"error": "empty archive"}
        target = files[0]
        # Check magic bytes for ZIP/APK vs Mach-O / script
        head = target.read_bytes()[:4]
        if target.suffix.lower() == ".apk" or head == b"PK\x03\x04":
            res = extract_apk_deep(target)
            if res.get("is_apk"):
                return res
        return extract_macos_deep(target)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", help="Path to MalwareBazaar encrypted zip")
    ap.add_argument("--file", help="Path to raw APK or macOS binary/script")
    ap.add_argument("--out", help="Optional JSON output path")
    args = ap.parse_args()

    if args.zip:
        res = inspect_raw_zip(Path(args.zip))
    elif args.file:
        p = Path(args.file)
        res = extract_apk_deep(p) if p.suffix.lower() == ".apk" else extract_macos_deep(p)
    else:
        ap.error("Provide --zip or --file")

    txt = json.dumps(res, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
        print(f"Wrote {args.out} ({len(txt)} chars)")
    else:
        print(txt)


if __name__ == "__main__":
    main()
