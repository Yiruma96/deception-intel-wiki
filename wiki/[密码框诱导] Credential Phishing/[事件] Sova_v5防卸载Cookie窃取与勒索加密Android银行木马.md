# [事件] Sova v5 防卸载、会话 Cookie 窃取与移动端勒索加密银行木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2022–2024 · 美国、欧洲、菲律宾等全球 200+ 家银行与加密货币应用（衍生出 Nexus/POISON）
* **涉事软件与样本**：`Sova` v4/v5（伪装 `Chrome`、`Amazon`、`Flash Player` `com.adobe.flashplayer` `8a6889610a18296e812fabd0a4ceb8b75caadc5cec1b39e8173c3e0093fd3a57`，Cleafy v5 MD5 `74b8956dc35fd8a5eb2f7a5d313e60ca`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 伪装成 `Chrome`、`Amazon`、NFT 工具或 `Flash Player` 图标诱导用户侧载安装（部分 v4 样本已移除独联体排除列表面向全球投放）。 | **【知名浏览器与电商图标仿冒】**<br>（一手报告未披露界面逐字诱骗原话） |
| **2. 诱导进入/下载** | 强迫诱导开启无障碍服务并隐藏桌面图标，启用强力「防卸载保护」：每当受害者进入系统设置尝试卸载或停用应用时，无障碍服务立即截获点击并强制弹回手机主屏，同步弹出假提示“该应用受保护”。 | — |
| **3. 端内强迫交互** | 针对 200+ 银行与加密应用注入高仿 WebView 登录覆盖层，并利用无障碍窃取受害者已登录 Google 账号的会话 Cookie、双因素认证动态码与银行卡信息。 | — |
| **4. 盗刷/收割** | 除传统银行盗刷外，v5 版本更集成了 AES 移动端文件勒索加密模块，可加密手机内全部照片与文档勒索赎金。 | — |

### 汇聚信源与样本
* [Cyble: SOVA Android Banking Trojan Technical Analysis](https://cyble.com/blog/nexus-the-latest-android-banking-trojan-with-sova-connections/)
* [Cleafy Labs: SOVA v4 & v5 Evolution — Protections, Cookie Theft & Ransomware](https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Sova_Chrome_SDK31_18Perms_WipeRansom_b01b74aa|[sample] Android_Sova_Chrome_SDK31_18Perms_WipeRansom_b01b74aa（Sova银行覆盖与勒索木马仿Chrome：SDK 31仅18权限+泄露AOSP密钥+引导开启无障碍+远程擦除device_admin_wipe与Cookie窃密）]]（`sha256:b01b74aaf249` · 本地实样已落盘）
- [[samples/[sample] Android_Sova_ChromeAccessibilityScan_7c805f51|[sample] Android_Sova_ChromeAccessibilityScan_7c805f51（Sova银行木马假Chrome：温和描述伪装无障碍安全扫描+excludeFromRecents隐藏引导+加密二阶段载荷）]]（`sha256:7c805f51ee3b` · 本地APK与审计目录已落盘）

- [`[sample] Sova_com.help.marine_724a5617.md`](./samples/%5Bsample%5D%20Sova_com.help.marine_724a5617.md) — 罕见脱壳全明文 `dump.apk`（15 项 DEX 行为 API 全命中 + 双离线 HTML 教学 `assets/chrome.html` & 含 `AC_NAME_HERE` 模板 `assets/unique.html` + 4 语种数据保护话术 + Trust Wallet 助记词爬取 + `assets/npci/npci_otp_rules.json` OTP 正则库）
- [Sova (`com.civil.concert` / `15eae913`) — 假Chrome更新三步图文教学+12张截图与APK Sig Block 42载荷隐藏实测逆向](samples/[sample]%20Sova_com.civil.concert_15eae913.md)
- [Sova (`com.card.gift` / `f3fc80a8`) — 仿PancakeSwap去中心化钱包+动画鼠标高仿系统设置HTML与死链Reject按钮实测逆向](samples/[sample]%20Sova_com.card.gift_f3fc80a8.md)
- [[[sample] Sova_ArasKargoA11yInsights_6f7e57ed]] — 真机 UTG 实测 Sova 样本，冒用土耳其快递品牌 `Aras Kargo`，空壳 Launcher 经 `DexClassLoader` 解密后先弹假系统检查框再三步教学逼开无障碍，尤为狡猾的是直接盗用微软开源工具 `Accessibility Insights` 文案充当 `android:description` 洗白权限用途。
- [[[sample] Sova_TinderRedOverlayA11yInsights_ec5b083c]] — 真机 UTG 实测 Sova 样本，外壳冒充交友会员 `Tinder Platinum`，本地 HTML 却弹出“Chrome 浏览器更新”教学并叠加**整屏红色悬浮遮罩**，无障碍描述再次盗用微软开源 `Accessibility Insights` 合规文案洗白权限诉求。
- [[[sample] Sova_ChromeOEM3StepUpdate_bbaf483c]] — 真机 UTG 实测 Sova 样本（`com.crop.horse` / 内部 `by.onliner.catalog`，冒充 `Chrome`），冷启动以本地 HTML 伪称“浏览器更新成功”并按不同手机厂商定制三步教学，配合“开启无障碍保护数据”恐吓弹窗与盗用“扫描无障碍问题”描述诱权。
