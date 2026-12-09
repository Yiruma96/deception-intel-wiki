#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MalwareBazaar (bazaar.abuse.ch) 在野样本检索、下载、解压与 Android APK 自动化静态逆向入库脚本
每个下载分析的样本均自动在 wiki/[样本逆向报告] Sample Analysis/ 生成独立 Wiki 报告并更新 manifest.json。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

import pyzipper
import requests

ROOT = Path(__file__).resolve().parent.parent.parent
CFG_PATH = ROOT / "playbooks" / "config" / "api_keys.json"
MANIFEST_PATH = ROOT / "corpus" / "manifest.json"
RAW_DIR = ROOT / "corpus" / "samples" / "raw"
UNPACK_DIR = ROOT / "corpus" / "samples" / "unpacked"
SAMPLE_WIKI_DIR = ROOT / "corpus" / "samples" / "reports"
MB_API = "https://mb-api.abuse.ch/api/v1/"

HIGH_RISK_PERMS = {
    "android.permission.BIND_ACCESSIBILITY_SERVICE",
    "android.permission.SYSTEM_ALERT_WINDOW",
    "android.permission.REQUEST_INSTALL_PACKAGES",
    "android.permission.RECEIVE_SMS",
    "android.permission.READ_SMS",
    "android.permission.SEND_SMS",
    "android.permission.READ_CONTACTS",
    "android.permission.CALL_PHONE",
    "android.permission.PROCESS_OUTGOING_CALLS",
    "android.permission.BIND_DEVICE_ADMIN",
    "android.permission.NFC",
    "android.permission.CAMERA",
    "android.permission.RECORD_AUDIO",
    "android.permission.QUERY_ALL_PACKAGES",
    "android.permission.FOREGROUND_SERVICE",
    "android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS",
}

LURE_KEYWORDS = [
    "accessibility", "无障碍", "辅助功能", "服务", "update", "更新", "补丁", "安全验证",
    "password", "密码", "pin", "cvv", "otp", "验证码", "银行卡", "提现", "解冻",
    "个税", "保证金", "刷流水", "邀请码", "客服", "usdt", "trc20", "wallet", "seed", "mnemonic",
    "install", "overlay", "chrome", "security", "verify", "bank", "loan", "credit",
]


def load_cfg() -> dict:
    return json.loads(CFG_PATH.read_text(encoding="utf-8"))


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def save_manifest(m: dict) -> None:
    MANIFEST_PATH.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")


def mb_post(data: dict, stream: bool = False) -> requests.Response:
    key = load_cfg()["malwarebazaar_auth_key"]
    return requests.post(MB_API, headers={"Auth-Key": key}, data=data, timeout=45, stream=stream)


def query_tag(tag: str, limit: int = 10) -> list[dict]:
    r = mb_post({"query": "get_taginfo", "tag": tag, "limit": limit})
    r.raise_for_status()
    j = r.json()
    return j.get("data", []) if j.get("query_status") == "ok" else []


def query_hash(sha256: str) -> dict | None:
    r = mb_post({"query": "get_info", "hash": sha256})
    r.raise_for_status()
    j = r.json()
    if j.get("query_status") == "ok" and j.get("data"):
        return j["data"][0]
    return None


def download_and_extract(sha256: str) -> Path | None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = RAW_DIR / f"{sha256}.zip"
    if not zip_path.exists():
        r = mb_post({"query": "get_file", "sha256_hash": sha256}, stream=True)
        if r.status_code != 200 or r.headers.get("Content-Type", "").startswith("application/json"):
            return None
        with open(zip_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=65536):
                if chunk:
                    f.write(chunk)
    out_dir = UNPACK_DIR / sha256[:16]
    out_dir.mkdir(parents=True, exist_ok=True)
    with pyzipper.AESZipFile(zip_path) as zf:
        zf.pwd = b"infected"
        zf.extractall(out_dir)
    extracted = [p for p in out_dir.iterdir() if p.is_file()]
    return extracted[0] if extracted else None


def analyze_apk(apk_path: Path) -> dict:
    from androguard.core.apk import APK
    import zipfile

    info: dict = {"file_size": apk_path.stat().st_size, "is_apk": False}
    try:
        apk = APK(str(apk_path))
        info["is_apk"] = True
        info["package"] = apk.get_package() or "unknown"
        info["app_name"] = apk.get_app_name() or ""
        info["version_name"] = apk.get_androidversion_name() or ""
        info["min_sdk"] = apk.get_min_sdk_version() or ""
        info["target_sdk"] = apk.get_target_sdk_version() or ""
        perms = sorted(set(apk.get_permissions() or []))
        info["permissions_total"] = len(perms)
        info["high_risk_permissions"] = [p for p in perms if p in HIGH_RISK_PERMS]
        info["activities"] = (apk.get_activities() or [])[:25]
        info["services"] = (apk.get_services() or [])[:20]
        info["receivers"] = (apk.get_receivers() or [])[:20]
        info["has_accessibility_service"] = any("accessibility" in s.lower() for s in info["services"]) or (
            "android.permission.BIND_ACCESSIBILITY_SERVICE" in perms
        )
        # Scan manifest XML + DEX raw ascii/utf-8 strings for URLs, TRC-20, lure hits
        raw_blob = b""
        with zipfile.ZipFile(apk_path, "r") as zf:
            names = zf.namelist()
            info["has_flutter_so"] = any("libapp.so" in n for n in names)
            info["has_uniapp"] = any("apps/__UNI__" in n or "dcloud" in n.lower() for n in names)
            info["has_webview_assets"] = any(n.startswith("assets/") and n.endswith((".html", ".js")) for n in names)
            info["xml_accessibility_configs"] = [n for n in names if "access" in n.lower() and n.endswith(".xml")][:10]
            for n in names:
                if n.endswith(".dex") or n == "resources.arsc":
                    try:
                        raw_blob += zf.read(n)[:4_000_000]
                    except Exception:
                        pass
        urls = sorted(set(re.findall(rb"https?://[A-Za-z0-9.\-_/:\?=&%]{6,120}", raw_blob)))
        urls_s = [u.decode("utf-8", "ignore") for u in urls if not any(b in u for b in (b"schemas.android.com", b"w3.org", b"apache.org", b"google.com/android", b"googleapis.com", b"gstatic.com", b"ns.adobe.com"))][:25]
        info["urls"] = urls_s
        trc20 = sorted(set(re.findall(rb"\bT[1-9A-HJ-NP-Za-km-z]{33}\b", raw_blob)))
        info["trc20"] = [t.decode("ascii", "ignore") for t in trc20][:10]
        lower_text = raw_blob.decode("utf-8", "ignore").lower()
        info["lure_hits"] = [kw for kw in LURE_KEYWORDS if kw in lower_text][:20]
    except Exception as e:
        info["error"] = str(e)
    return info


def infer_track(meta: dict, apk_info: dict) -> str:
    tags = " ".join(meta.get("tags") or []).lower()
    sig = (meta.get("signature") or "").lower()
    blob = f"{tags} {sig} {' '.join(apk_info.get('high_risk_permissions', [])).lower()}"
    if "bind_accessibility_service" in blob or apk_info.get("has_accessibility_service") or any(k in blob for k in ("anatsa", "brokewell", "octo", "godfather", "coper", "ermac", "hook", "vultur", "medusa")):
        return "高危权限诱导"
    if any(k in blob for k in ("phish", "credential", "pin", "overlay", "fakebank", "banker")):
        return "密码框诱导"
    return "金融欺诈"


def write_sample_wiki(meta: dict, apk_path: Path, apk_info: dict, track: str) -> Path:
    SAMPLE_WIKI_DIR.mkdir(parents=True, exist_ok=True)
    sha256 = meta["sha256_hash"]
    sig = meta.get("signature") or "UnknownFamily"
    pkg = apk_info.get("package") or meta.get("file_name") or sha256[:12]
    safe_pkg = re.sub(r"[^A-Za-z0-9._-]+", "_", pkg)[:40]
    fname = f"[sample] {sig}_{safe_pkg}_{sha256[:8]}.md"
    out_path = SAMPLE_WIKI_DIR / fname

    perms_md = "\n".join(f"- `{p}`" for p in apk_info.get("high_risk_permissions", [])) or "- 未检出清单级高危权限（可能为壳层动态加载或非标准包）"
    urls_md = "\n".join(f"- `{u}`" for u in apk_info.get("urls", [])[:15]) or "- 未直接提取到明文外联 URL（可能加密或存于原生 SO）"
    acts_md = "\n".join(f"- `{a}`" for a in apk_info.get("activities", [])[:12]) or "- 无"
    svcs_md = "\n".join(f"- `{s}`" for s in apk_info.get("services", [])[:10]) or "- 无"

    body = f"""---
sha256: {sha256}
family: "{sig}"
package: "{pkg}"
app_name: "{apk_info.get('app_name', '')}"
track: {track}
source: MalwareBazaar
first_seen: "{meta.get('first_seen', '')}"
analyzed_at: {datetime.now().strftime('%Y-%m-%d')}
---

# [样本剖析] {sig} / {pkg}（`{sha256[:12]}`）

- **主归属赛道**：{track}
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/{sha256}/](https://bazaar.abuse.ch/sample/{sha256}/)
- **基础元数据**：文件名 `{meta.get('file_name', '')}` | 体积 `{apk_info.get('file_size', 0):,}` B | 标签 `{', '.join(meta.get('tags') or [])}` | 首次捕获 `{meta.get('first_seen', '')}`
- **包结构与壳层特征**：应用名 `{apk_info.get('app_name', '')}` | `minSdk={apk_info.get('min_sdk', '')}` / `targetSdk={apk_info.get('target_sdk', '')}` | Flutter `libapp.so`=`{apk_info.get('has_flutter_so', False)}` | UniApp=`{apk_info.get('has_uniapp', False)}` | 内置 WebView 资产=`{apk_info.get('has_webview_assets', False)}`

## 一、高危权限与无障碍/覆盖层风险面（共 {apk_info.get('permissions_total', 0)} 项权限）
{perms_md}

- **是否注册无障碍服务/权限**：`{apk_info.get('has_accessibility_service', False)}`
- **无障碍 XML 配置文件**：`{', '.join(apk_info.get('xml_accessibility_configs', [])) or '无'}`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
{acts_md}

### Services（前 10 个）
{svcs_md}

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
{urls_md}

- **疑似 TRC-20 地址**：`{', '.join(apk_info.get('trc20', [])) or '无'}`
- **诱骗语义关键词命中**：`{', '.join(apk_info.get('lure_hits', [])) or '无'}`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `{apk_path.name}` 送入 `C:\\my_huawei\\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
"""
    out_path.write_text(body, encoding="utf-8")
    return out_path


def process_sample(sha256: str, meta: dict | None = None, track_override: str = "", force: bool = False) -> dict:
    manifest = load_manifest()
    for item in manifest["samples"]:
        if item["sha256"] == sha256 and not force:
            return {"status": "duplicate", "sha256": sha256, "note_path": item["note_path"]}

    if meta is None:
        meta = query_hash(sha256)
    if not meta:
        return {"status": "not_found", "sha256": sha256}

    extracted = download_and_extract(sha256)
    if not extracted:
        return {"status": "download_failed", "sha256": sha256}

    apk_info = analyze_apk(extracted) if extracted.suffix.lower() == ".apk" or meta.get("file_type") == "apk" else {"file_size": extracted.stat().st_size, "is_apk": False}
    track = track_override or infer_track(meta, apk_info)
    note_path = write_sample_wiki(meta, extracted, apk_info, track)

    entry = {
        "sha256": sha256,
        "family": meta.get("signature") or "Unknown",
        "file_name": meta.get("file_name") or extracted.name,
        "package": apk_info.get("package", ""),
        "app_name": apk_info.get("app_name", ""),
        "track": track,
        "tags": meta.get("tags") or [],
        "high_risk_permissions": apk_info.get("high_risk_permissions", []),
        "note_path": str(note_path.relative_to(ROOT)).replace("\\", "/"),
        "analyzed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    manifest["samples"] = [s for s in manifest["samples"] if s["sha256"] != sha256]
    manifest["samples"].append(entry)
    save_manifest(manifest)
    return {"status": "analyzed", "sha256": sha256, "package": entry["package"], "family": entry["family"], "track": track, "note_path": entry["note_path"]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sha256", default="")
    ap.add_argument("--tag", default="")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--track", default="")
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    if args.sha256:
        print(json.dumps(process_sample(args.sha256, track_override=args.track, force=args.force), ensure_ascii=False))
    elif args.tag:
        items = query_tag(args.tag, args.limit)
        out = []
        for it in items:
            if args.download:
                out.append(process_sample(it["sha256_hash"], meta=it, track_override=args.track, force=args.force))
            else:
                out.append({"sha256": it["sha256_hash"], "file_name": it.get("file_name"), "signature": it.get("signature"), "tags": it.get("tags")})
        print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
