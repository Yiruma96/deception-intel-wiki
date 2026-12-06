# [事件] Atomic macOS Stealer (AMOS) 搜索广告假 Homebrew 与死循环系统密码框窃密

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 macOS 开发者与加密资产持有者（Unit 42 追踪持续活跃至 2026 年 9 月，地下月租 3,000 美元）
* **涉事软件与样本**：`AMOS`（仿冒 `Homebrew` `brewe.sh`、`TradingView` `trabingviews.com`、`CleanMyMac X` `macpaw.us`、`Notion`、`Ledger Live`，DMG `6b0bde56810f7c0295d57c41ffa746544a5370cedbe514e874cf2cd04582f4b0`、载荷 `ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Google 恶意搜索广告、X 推广与假 GitHub 仓库截流搜索 `Homebrew`、`Notion`、`TradingView` 等工具的 macOS 用户。 | **【伪造官方认证徽章下载页】**<br>页面标题：「Download for macOS」配虚假「Verified Publisher」认证徽章。 |
| **2. 诱导进入/下载** | 引导用户右键打开临时签名 `.dmg` 绕过 Gatekeeper，或诱导将页面上的 `curl` / Base64 终端安装命令粘贴至 macOS Terminal 执行。 | — |
| **3. 端内强迫交互** | 检测虚拟机后**无限循环弹出高仿 macOS 原生系统认证密码框**（不输入正确开机密码则反复死缠烂打无法关闭），直至受害者妥协输入管理员密码。 | — |
| **4. 盗刷/收割** | 解锁 Apple Keychain、窃取浏览器密码/Cookie、Telegram 与 Apple Notes，并克隆替换本机 `/Applications/Ledger Live.app` 持久窃取助记词。 | — |

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_AMOS_v2_UniversalFat_AdHoc_StealerV2_202612_6cbcd5c5|macOS 2026-12 AMOS Universal Fat 实样（706KB C++ 链接器签名直接暴露 macos-stealer-v2-55554944）]]（`6cbcd5c5b3c1`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AppleScript_20Digit_Polymorphic_PwdModal_202603_2b528e87|macOS 2026-03 同日 20 位随机标识符多态混淆 AppleScript 假密码框实样（xxx59361 / 3 倍膨胀）]]（`2b528e876b77`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AppleScript_SingleButton_Helper_PwdModal_Plain_202603_91bd5c7c|macOS 2026-03 明文 AppleScript 单按钮假密码框窃密实样（xxx89413 / C2 172[.]94[.]9[.]250）]]（`91bd5c7ce5da`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AMOS_PasswordInFilename_AppPassword123Zip_126bb2ee|[sample] macOS_AMOS_PasswordInFilename_AppPassword123Zip_126bb2ee（AMOS文件名明示解压密码实样App_Password_123.zip：506KB加密归档借口令123绕过邮件与云端静态扫描）]]（`sha256:126bb2ee2004` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d|[sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）]]（`sha256:6e75ee9dae01` · 本地实样已落盘）
- [[samples/[sample] macOS_MB_CommandBuild_LinkerSigned55554944_Fat_fdcd5d21|[sample] macOS_MB_CommandBuild_LinkerSigned55554944_Fat_fdcd5d21（本地MB库macOS窃密实样commandbuild：443KB C++双架构Mach-O与commandbuild-55554944链接器临时签名指纹）]]（`sha256:fdcd5d218a0c` · 本地实样已落盘）
- [[samples/[sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6|[sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6（2026-08-09 AtomicStealer helper实样：setup-55554944链接器Ad-Hoc签名簇+298KB精简C++双架构窃密器）]]（`sha256:c48bd4f678a4` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `AtomicStealer (AMOS)` / `zoom.scpt` | `3803279044bccd2a...` | 冒充 `System Preferences` 单按钮 `Continue` 假密码框（Zoom 录屏借口 + 150s 超时重弹 + 本机 `dscl` 验密循环 + 14 类桌面钱包窃取） | [查看完整逆向](./samples/%5Bsample%5D%20AmosStealer_zoom.scpt_38032790.md) |

### 汇聚信源与样本
* [Palo Alto Unit 42: Atomic macOS (AMOS) Stealer Activity Tracking (2026)](https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity/)
* [Hunt.io: Odyssey Stealer & AMOS Hit macOS Developers with Fake Homebrew Sites](https://hunt.io/blog/macos-odyssey-amos-malware-campaign)
* [Trend Micro: MDR Analysis of the AMOS Stealer Campaign (2025)](https://www.trendmicro.com/ja_jp/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
- [AtomicStealer (`99410c62`) — 2026-10 链接Security与CoreGraphics框架的1.23MB双架构Ad-Hoc窃密Mach-O实测逆向](samples/[sample]%20AtomicStealer_MachO_SecurityFW_99410c62.md)
- [[[sample] AMOS_BrewImageTool_82a92b07]] — 2026-12-06 同期捕获的 5.32 MB AMOS 变种，特意将 Ad-Hoc 签名标识伪装为 macOS 开发者常用的 Homebrew 服务命名风格 `brew.mxcl.image_tool` 并链接 `CoreGraphics`，与 `78642c46` 共用同一套 Base64 加密打包模板。
- [[[sample] MacStealer_TerminalDsclPwdLoop_d8740546]] — 仅 445 字节的极简高危 Bash 脚本：完全放弃 GUI `osascript` 弹窗，改在终端内用 `while true` 死循环打印仿 `sudo` 提示 `System Password: `，实时调用 `dscl . -authonly` 校验用户输入直到正确，将明文密码写入 `/tmp/.pass` 后用 `sudo -S` 静默运行远端载荷 `putuartana[.]com/ftwo/update`。
