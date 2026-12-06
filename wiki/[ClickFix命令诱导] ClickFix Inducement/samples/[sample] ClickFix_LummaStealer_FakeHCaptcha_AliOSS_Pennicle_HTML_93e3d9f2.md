---
title: "ClickFix LummaStealer 假 hCaptcha 人机验证页（三大主流 CAPTCHA 全覆盖 + 阿里云新加坡 OSS 托管载荷实样）"
type: sample_analysis
track: "ClickFix"
platform: "Windows"
family: "LummaStealer-hCaptcha-ClickFix"
sha256: "93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe"
first_seen: "2024-11-17"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\93e3d9f27acfa81d\93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip"
attack_surface: ["Web-ClickFix-Clipboard", "Web-FakeHCaptcha-Impersonation", "Web-Cloud-OSS-Payload-Hosting"]
coercion_mechanisms: ["fake-hcaptcha-bot-check-lure", "step-by-step-verification-popup"]
evasion_techniques: ["worldvectorlogo-hcaptcha-svg-hotlink", "alibaba-cloud-oss-whitelist-hosting", "split-cmdvar-powershell-assembly"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# ClickFix LummaStealer 假 hCaptcha 人机验证页（三大主流 CAPTCHA 全覆盖 + 阿里云新加坡 OSS 托管载荷实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe` |
| **原始交付文件名 / 归档** | `step_finalized_hcaptcha-bot-checking.html` |
| **归属家族 / 赛道** | `LummaStealer-hCaptcha-ClickFix` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-11-17`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,473` 字节 |
| **本地落盘路径（永久留存）** | [93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/93e3d9f27acfa81d/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.html) |
| **本地归档路径** | [93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip) |
| **父级事件档案** | [[[事件] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群]] |

## 2. 核心发现摘要

4.47 KB 假 **`hCaptcha`** ClickFix 页面 `step_finalized_hcaptcha-bot-checking.html`（`93e3d9f2`，`LummaStealer` 关联）。连同本库已实测落盘的假 **Cloudflare Turnstile** 与假 **Google reCAPTCHA**，本样本正式集齐**全球三大主流 CAPTCHA 验证品牌 100% 仿冒实证**；页面热链 `cdn[.]worldvectorlogo[.]com/logos/hcaptcha-2[.]svg` 渲染徽标，用 `${cmdVar1} ${cmdVar2} ${cmdVar3} ${cmdVar4}` 拼接剪贴板指令并指向 **阿里云新加坡 OSS 桶 `hxxps://storageinstance[.]oss-ap-southeast-1[.]aliyuncs[.]com/link/process/pennicle[.]txt`** 托管二阶段 `LummaStealer` 加载脚本。

## 3. 逆向与静态结构实证

- 三大 CAPTCHA 仿冒闭环 + 变量切片拼接：热链正版 hCaptcha SVG 徽标降低戒备，点击后经模板字符串组装命令调用 `navigator.clipboard.writeText(powershellCommand)` 并触发 `showVerificationSteps()` 引导按 `Win+R -> Ctrl+V -> Enter`。
- 阿里云 OSS 跨活动高频复用：与 Wave 38 假 reCAPTCHA（`zip-store.oss-ap-southeast-1.aliyuncs.com` `1882cd2a`）均寄生阿里云新加坡 OSS 托管 `.txt` 载荷，证实该公有云区域已成为 ClickFix 地下白域托管热点。

## 4. 完整诱导与攻击链还原

诱导进入假 `hCaptcha` 人机校验页 -> 点击复选框后将指向阿里云 OSS `pennicle.txt` 的命令写入剪贴板并弹出验证步骤 -> 受害者执行后内存拉取 `LummaStealer` 窃取全套浏览器密码与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-ClickFix-Clipboard`, `Web-FakeHCaptcha-Impersonation`, `Web-Cloud-OSS-Payload-Hosting`
- **诱导心理机制**：`fake-hcaptcha-bot-check-lure`, `step-by-step-verification-popup`
- **对抗逃逸特征**：`worldvectorlogo-hcaptcha-svg-hotlink`, `alibaba-cloud-oss-whitelist-hosting`, `split-cmdvar-powershell-assembly`
- **分层落地判定**：`SG` 与 `page-tagger` 针对非官方域热链 `hcaptcha`/`recaptcha`/`turnstile` 徽标并绑定 `clipboard.writeText` + 引导操作弹窗实现三大 CAPTCHA 品牌通杀拦截；`HSDR` 在 `Win+R` 入口拦截阿里云 OSS `.txt` 远程内存执行。
