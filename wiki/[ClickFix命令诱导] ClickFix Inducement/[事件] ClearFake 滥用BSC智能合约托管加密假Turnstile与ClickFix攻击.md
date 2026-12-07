---
title: "[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2023-07 – 2025-03"
region: "全球 44 种语言（9,300+ 被篡改站点）"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2023-07 – 2025-03 ｜ **主要波及地区**：全球 44 种语言（9,300+ 被篡改站点） ｜ **目标端侧**：Windows ｜ **关联组织/家族**：ClearFake（EtherHiding 框架）

## 一、事件核心摘要

Sekoia（2025-03）测绘出超 9,300 个被 ClearFake 篡改的合法 WordPress 站点（峰值单日 20 万访客）：浏览器直接查询币安智能链（BSC）合约拉取 AES-GCM 加密假 Turnstile/reCAPTCHA 页面与链上 PowerShell/MSHTA 命令，诱导 `Win+R` 粘贴投递 Emmenhtal Loader 与 Lumma/Vidar。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 被黑网站加载 Web3 脚本：访客打开被篡改合法站点触发 `web3.js` 向 BSC 合约发 RPC 请求。
- 2. 链上解密全屏假验证页：从合约 ABI 解密出 Cloudflare Pages 托管的 44 语种假 Turnstile/9 宫格验证。
- 3. 剪贴板写入伪装音视频命令：点击验证后静默写入带 `# Restart DNS service...` 注释的 PowerShell/MSHTA 命令。
- 4. 执行下载伪装载荷：用户 `Win+R` → `Ctrl+V` → `Enter` 后下载伪装成 `.mp4`/`.mp3` 的 Emmenhtal Loader 落地窃密器。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- BSC 钱包：`0x9179dda8B285040Bf381AABb8a1f4a1b8c37Ed53`；方法 ID：`0x67685e3e`；9,300+ 被黑站点。

## 四、一手权威报告逐字原话

> Our security system has identified irregular web activity originating from your IP address. Automated verification attempts have failed, and we were unable to confirm that you are a legitimate user.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 拦截网页访问 BSC RPC 后写入剪贴板并诱导运行 `mshta.exe` 加载 `.mp4` 伪装载荷。

## 六、一手权威信源

- [ClearFake's New Widespread Variant: Increased Web3 Exploitation for Malware Delivery - Sekoia](https://www.sekoia.com/blog/clearfakes-new-widespread-variant-increased-web3-exploitation-for-malware-delivery)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202609_ClearFake_WindowsUpdateAssistant_141MB_AzureTeam2026_BitnessAutoPipe_PS1_5d05c8ae|Windows 2026-09 ClearFake 伪造微软 Azure 团队 Windows Update Assistant（1.41 MB 注释稀释 + R9-005f 32/64 位宿主自动校验重管道执行实样）]]（`2026-09-22` | `Windows` | `5d05c8ae987c`）
- [[samples/[sample] Windows_202610_ClearFake_ACRStealer_FakeElectronASAR_GzipMarshalPy_VirtualProtect_729f917a|Windows 2026-10 ClearFake 伪装 Electron 归档 app2.asar（实为 534 KB gzip+marshal Python 字节码，ctypes.VirtualProtect(0x40) 内存拉起 PE 实样）]]（`2026-10-06` | `Windows` | `729f917a016d`）
- [[samples/[sample] Windows_202610_ClearFake_ACRStealer_Stage2Decoded_ASCIIArmor_MemWipe_PS1_a826b9cc|Windows 2026-10 ClearFake 投递 ACRStealer 无文件壳脚本 stage2_decoded.ps1（370 KB ASCII 编码块内存注入 + Array.Clear 痕迹擦除实样）]]（`2026-10-06` | `Windows` | `a826b9cc584b`）
- [[samples/[sample] Web_202604_ClickFix_Russian4Step_CSRF_DynamicAPI_Captcha_f678e909|Web 2026-04 俄语开发 4 步状态机 CSRF 保护 ClickFix HTML（/get_captcha_text 动态云端注入剪贴板命令实样）]]（`f678e909972a` · `Web` · 本地实样已落盘）
