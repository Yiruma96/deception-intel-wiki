import json, re, shutil, subprocess, urllib.parse
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")
raw_rep_dir = root / "corpus" / "samples" / "reports"
raw_rep_dir.mkdir(parents=True, exist_ok=True)
old_sdir = root / "wiki" / "[样本逆向报告] Sample Analysis"

def match_event(fname: str, fam: str, pkg: str, sha: str):
    fl, faml, pkgl, shal = fname.lower(), fam.lower(), pkg.lower(), sha.lower()
    if "feiqq" in fl or "nhncapital" in fl:
        return ("[金融欺诈] Financial Fraud", "[事件] FeiQQ与NHNCapital在野涉诈APK代码级逆向实证.md")
    if "macos五类诱骗" in fname:
        return ("[ClickFix命令诱导] ClickFix Inducement", "[事件] ClickLock与MacSync与AmnesiaStealer的macOS伪验证命令诱导.md")
    if faml in ("btmobrat", "btmob", "coper", "mamont"):
        return ("[密码框诱导] Credential Phishing", "[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md")
    if faml in ("godfather", "hook"):
        return ("[密码框诱导] Credential Phishing", "[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md")
    if faml in ("ermac", "cerberus"):
        return ("[密码框诱导] Credential Phishing", "[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md")
    if faml == "crocodilus":
        return ("[密码框诱导] Credential Phishing", "[事件] Crocodilus与SparkCat加密钱包助记词钓鱼.md")
    if faml == "phantomcard" or "nfupay" in pkgl:
        return ("[密码框诱导] Credential Phishing", "[事件] NFC欺诈幽灵NFUPay与PhantomCard与DevilNFC霸屏贴卡中继.md")
    if faml in ("ngate", "supercardx") or "relay.emitter" in pkgl or "relay.reader" in pkgl or "ghostnfc" in pkgl:
        return ("[密码框诱导] Credential Phishing", "[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md")
    if faml in ("vultur", "sharkbot", "hydra"):
        return ("[高危权限诱导] Permission Inducement", "[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md")
    if faml == "chameleon":
        return ("[高危权限诱导] Permission Inducement", "[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md")
    if faml in ("spynote", "craxsrat", "ahmyth", "dogerat"):
        return ("[高危权限诱导] Permission Inducement", "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md")
    if faml == "golddigger":
        return ("[高危权限诱导] Permission Inducement", "[事件] GoldPickaxe与GoldKefu刷脸活体窃取木马.md")
    if faml in ("grandoreiro", "mekotio", "coyote", "mispadu") or shal.startswith(("305e220e", "4f90de1a", "ed9f268b", "2150f38c")):
        return ("[密码框诱导] Credential Phishing", "[事件] Grandoreiro与Mekotio与Coyote与Mispadu拉美欧网银锁屏遮罩与二维码挖洞木马.md")
    if shal.startswith("b2270c29") or "mehrafraz.sysupdate" in pkgl:
        return ("[高危权限诱导] Permission Inducement", "[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置.md")
    if shal.startswith("feaa6fc6") or "tzrat" in pkgl:
        return ("[高危权限诱导] Permission Inducement", "[事件] TZRat天泽远控与RatHat无障碍自配对无线调试ADB.md")
    if shal.startswith(("918fa52a", "be998574")):
        return ("[高危权限诱导] Permission Inducement", "[事件] 酒店与客机恶意WiFi强制门户劫持CaptiveCrunch伪更新与设备码钓鱼.md")
    if "xpbju.hoaa" in pkgl:
        return ("[金融欺诈] Financial Fraud", "[事件] 虚假无货源跨境电商垫资与闭店推流费骗局（臻选与假TikTok）.md")
    return None

def extract_sample_highlights(md_text: str):
    m_sha = re.search(r'sha256:\s*"?([0-9a-fA-F]{12,64})"?', md_text)
    m_fam = re.search(r'family:\s*"?([^"\n]+)"?', md_text)
    m_pkg = re.search(r'package:\s*"?([^"\n]+)"?', md_text)
    sha = m_sha.group(1) if m_sha else "—"
    fam = m_fam.group(1).strip() if m_fam else ""
    pkg = m_pkg.group(1).strip() if m_pkg else ""
    perms = []
    for p in re.findall(r'android\.permission\.([A-Z0-9_]+)', md_text):
        if p not in perms:
            perms.append(p)
    m_app = re.search(r'应用显示名称.*?`([^`]+)`', md_text)
    app_label = m_app.group(1) if m_app else ""
    feats = []
    if app_label:
        feats.append(f"伪装名 `{app_label}`")
    if perms:
        feats.append("高危权限: `" + "`, `".join(perms[:5]) + "`")
    else:
        feats.append("静态解包与代码/载荷逆向实证")
    disp_id = f"`{fam}` / `{pkg}`" if (fam and pkg and fam != "UnknownFamily") else (f"`{pkg}`" if pkg else "专题逆向实证")
    return disp_id, sha, "；".join(feats), fam, pkg

# Clean up legacy folder if it ever reappears
if old_sdir.exists():
    for sf in sorted(old_sdir.glob("*.md")):
        if sf.name != "[样本逆向报告] Sample Analysis.md":
            shutil.copy2(sf, raw_rep_dir / sf.name)
    shutil.rmtree(old_sdir, ignore_errors=True)

# Collect all candidate sample markdowns from corpus/samples/reports/ AND wiki/*/samples/
candidate_by_name = {}
for sf in sorted(raw_rep_dir.glob("*.md")):
    candidate_by_name[sf.name] = sf
for sf in sorted((root / "wiki").glob("*/samples/*.md")):
    candidate_by_name.setdefault(sf.name, sf)

event_mounted_rows = {}
resolved_rel_by_fname = {}

for fname, sf in sorted(candidate_by_name.items()):
    raw_t = sf.read_text(encoding="utf-8", errors="replace")
    raw_t = raw_t.replace(r"C:\Users\admin\dec\\", "本地反编译目录 ").replace(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki\\", "")
    disp_id, sha, feat_summary, fam, pkg = extract_sample_highlights(raw_t)
    #Ensure backup in raw_rep_dir
    (raw_rep_dir / fname).write_text(raw_t, encoding="utf-8")
    target = match_event(fname, fam, pkg, sha)
    if target:
        cat_folder, ev_file = target
        dest_dir = root / "wiki" / cat_folder / "samples"
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest_file = dest_dir / fname
        dest_file.write_text(raw_t, encoding="utf-8")
        resolved_rel_by_fname[fname] = str(dest_file.relative_to(root))
        sha_disp = f"`{sha[:16]}...`" if len(sha) > 16 else f"`{sha}`"
        row = f"| {disp_id} | {sha_disp} | {feat_summary} | [查看完整逆向](./samples/{urllib.parse.quote(fname)}) |"
        event_mounted_rows.setdefault((cat_folder, ev_file), []).append(row)
    else:
        resolved_rel_by_fname[fname] = str((raw_rep_dir / fname).relative_to(root))

# Fix manifest.json paths across BOTH samples AND sources so Missing files == 0!
manifest_p = root / "corpus" / "manifest.json"
manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
for sm in manifest.get("samples", []):
    np = sm.get("note_path", "")
    fn = Path(np).name
    if fn in resolved_rel_by_fname:
        sm["note_path"] = resolved_rel_by_fname[fn]
for src in manifest.get("sources", []):
    np = src.get("note_path", "")
    if np and not (root / np).exists():
        fn = Path(np).name
        if fn in resolved_rel_by_fname:
            src["note_path"] = resolved_rel_by_fname[fn]
manifest_p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

# Embed mounted sample tables directly inside parent [事件] *.md pages
for md_p in sorted((root / "wiki").rglob("*.md")):
    if not md_p.name.startswith("[事件]"):
        continue
    txt = md_p.read_text(encoding="utf-8")
    txt = re.sub(r'\n?\*\s*关联样本剖析：`?wiki/\[样本逆向报告\] Sample Analysis/[^`\n]+`?.*', '', txt)
    txt = txt.replace("wiki/[样本逆向报告] Sample Analysis/", "./samples/")
    txt = re.sub(r'\n### 实测在野样本逆向剖析（直接挂载）[\s\S]*?(?=\n### 汇聚信源与样本)', '\n', txt)
    key = (md_p.parent.name, md_p.name)
    if key in event_mounted_rows:
        rows = event_mounted_rows[key]
        mount_block = (
            "\n### 实测在野样本逆向剖析（直接挂载）\n\n"
            "| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |\n"
            "| :--- | :--- | :--- | :--- |\n"
            + "\n".join(rows)
            + "\n"
        )
        if "\n### 汇聚信源与样本" in txt:
            txt = txt.replace("\n### 汇聚信源与样本", mount_block + "\n### 汇聚信源与样本", 1)
        else:
            txt = txt.rstrip() + "\n" + mount_block
    md_p.write_text(txt, encoding="utf-8")

cats = [
    ("金融欺诈", "[金融欺诈] Financial Fraud"),
    ("高危权限诱导", "[高危权限诱导] Permission Inducement"),
    ("密码框诱导", "[密码框诱导] Credential Phishing"),
    ("ClickFix命令诱导", "[ClickFix命令诱导] ClickFix Inducement"),
]
counts = {}
total_events = 0
total_mounted_samples = sum(len(v) for v in event_mounted_rows.values())
cat_blocks = []
for label, folder in cats:
    fdir = root / "wiki" / folder
    ev_files = sorted([p for p in fdir.iterdir() if p.is_file() and p.suffix == ".md" and p.name.startswith("[事件]")])
    counts[label] = len(ev_files)
    total_events += len(ev_files)
    blk = [f"## {label}（{len(ev_files)} 篇事件档案）"]
    for p in ev_files:
        rel_url = "./" + urllib.parse.quote(f"{folder}/{p.name}")
        disp = p.stem.replace("[事件] ", "")
        has_smp = f" · 🔬含 `{len(event_mounted_rows[(folder, p.name)])}` 份实测样本剖析" if (folder, p.name) in event_mounted_rows else ""
        blk.append(f"- [{disp}]({rel_url}){has_smp}")
    blk.append("")
    cat_blocks.extend(blk)

idx_lines = [
    "# 端侧诱骗攻击情报 Wiki 总索引",
    "",
    f"> 最后更新：2026-12-03 · 当前已收录 **{total_events} 篇**多源汇聚真实事件档案（四大攻击面全链路覆盖，其中 **{len(event_mounted_rows)} 个**重点事件已直接内嵌挂载 **{total_mounted_samples} 份**在野样本静态逆向实证）、**{len(manifest.get('sources', []))}+ 篇**一手研报与警方通报溯源。",
    "",
    "## 核心导航与全局模式库",
    "- [攻击模式与套路总库（Attack Patterns）](./" + urllib.parse.quote("[攻击模式与套路] Attack Patterns/[攻击模式与套路] Attack Patterns.md") + ")",
    "- [情报信源测绘地图（Intelligence Source Map）](./" + urllib.parse.quote("[情报信源测绘地图] Intelligence Source Map.md") + ")",
    "- [演进与测绘日志（Evolution Log）](./log.md)",
    "",
]
idx_lines.extend(cat_blocks)
(root / "wiki" / "index.md").write_text("\n".join(idx_lines), encoding="utf-8")

readme_v2 = f"""# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库托管经安全白名单脱敏的纯文本诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。在野样本静态逆向结论均已**直接挂载于对应 `[事件] *.md` 页面内部**，不再单列样本分类文件夹；所有二进制原包均已在离线环境物理隔离。

## 四大攻击面目录（共 {total_events} 篇真实事件档案）

- **[总索引（点击查看全量目录）](./wiki/index.md)** · **[自治测绘宪章（AGENTS.md）](./AGENTS.md)** · **[事件模板规范（SCHEMA.md）](./SCHEMA.md)**
- **`wiki/[金融欺诈] Financial Fraud/`**（{counts['金融欺诈']} 篇 · 全链路通收：涵盖小红书/微博/抖音/闲鱼公域引流 → 客服聊天洗脑 → 侧载软件/代付收银台/远程锁机/寄黄金等跨平台长链及单应用闭环）
- **`wiki/[高危权限诱导] Permission Inducement/`**（{counts['高危权限诱导']} 篇 · 无障碍/受限设置绕过、屏幕共享、桌面远控、企业 SaaS OAuth 劫持与 IDE/MCP/扩展权限劫持）
- **`wiki/[密码框诱导] Credential Phishing/`**（{counts['密码框诱导']} 篇 · 银行与钱包覆盖层、二维码透明挖洞、BitB 伪弹窗、Passkey 降级、Apple MFA 轰炸与 NFC/eSIM/CVV2 钓鱼）
- **`wiki/[ClickFix命令诱导] ClickFix Inducement/`**（{counts['ClickFix命令诱导']} 篇 · FakeCAPTCHA、GlitchFix/FileFix/CrashFix、TDS 跨端命令诱导与虚假面试）
"""
(root / "README.md").write_text(readme_v2, encoding="utf-8")

subprocess.run(["python", str(root / "playbooks" / "scripts" / "update_source_map.py")], cwd=str(root), check=False)
chk = subprocess.run(["python", str(root / "playbooks" / "scripts" / "check_wiki.py")], cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace")
print(f"IDEMPOTENT MOUNT COMPLETE -> Events: {total_events} | Counts: {counts} | Events with mounted samples: {len(event_mounted_rows)} ({total_mounted_samples} samples)")
print(chk.stdout.strip())
