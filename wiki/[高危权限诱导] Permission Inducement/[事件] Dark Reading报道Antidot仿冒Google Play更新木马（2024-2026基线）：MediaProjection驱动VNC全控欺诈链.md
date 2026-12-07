# [事件] Dark Reading 报道 Antidot 仿冒 Google Play 更新木马（2024–2026 基线）：`MediaProjection` 驱动 VNC 全控欺诈链

- **追踪批次**：`Hop-183A`
- **涉及地区**：欧洲及全球（Android 金融与支付用户）
- **披露/更新时间**：2024-05-22
- **§0 准入自检**：符合 §0：完整涵盖仿冒“Google Play 更新”诱导侧载安装、无障碍服务权限骗取与利用 `MediaProjection` 实现实时 VNC 远程控屏（如同物理持机操作发起未授权交易）的经典端侧欺诈基线。

## 1. 机制与诱骗面综述

Dark Reading 披露的 Android 银行木马 Antidot（在 2024–2026 年间持续演化出 AppLite Banker 等变种）展示了仿冒“Google Play Update”叠加 `MediaProjection` VNC 全控的标准化欺诈范式。木马借助伪造的 Google Play 更新页面诱导侧载安装，落地后先以系统升级验证为借口引导开启 `AccessibilityService`，随后进一步利用 `MediaProjection` API 实现完整 VNC 远程控制能力——使攻击者能够实时监看终端画面、窃取私密信息并如同亲手握持受害者手机般直接在正版银行应用内执行未授权转账。

## 2. 端侧四阶段交互链

1. **入口伪装（假 Google Play 更新页诱导侧载）**：受害者访问钓鱼页面时弹出高仿 Google Play 升级提示，诱骗下载并安装伪装更新包 APK。
2. **阶梯权限诱导（无障碍 → `MediaProjection` 录屏授权）**：启动后引导开启 `AccessibilityService`，并进一步借无障碍辅助或前端话术诱导通过 `MediaProjection` 屏幕共享授权框。
3. **实时 VNC 远程接管**：基于 `MediaProjection` 回传实时屏幕画面并结合无障碍注入手势与点击，为操作员提供完整可视化的 VNC 远控体验。
4. **全链金融欺诈执行**：攻击者如同物理持机一般实时浏览余额、截获验证码并在正版金融客户端内发起大额未授权资金转移。

## 3. 核心要点提炼

- **`MediaProjection` + 无障碍构成“物理持机级”VNC 远控闭环**：彻底消弭远程欺诈与本人真机操作之间的行为差异。
- **“假 Google Play 更新”具有跨语种高信任转化率**：成为 Antidot 及其后续变种长期复用的经典入口诱饵。
- **端侧实时防录屏与防无障碍接管需同步部署**：缺一即可能被攻击者通过可视化控屏绕过银行静态风控。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截仿冒 Google Play 更新名称/图标的非官方签名侧载包，并检测同时集成 `MediaProjection` 与无障碍 VNC 手势派发模块的特征。
- **HSDR（高危行为动态审计）**：监测非系统应用在无障碍开启后迅速触发 `MediaProjection` 授权并由自动化手势代点允许，阻断金融应用运行期的后台 VNC 屏幕回传。
- **page-tagger（端侧界面意图分类）**：识别浏览器与落地页中的假冒“Google Play 立即更新”下载引导页及端内权限诱导弹窗。
- **3B Agent（端侧多模态语义研判）**：结合假冒 Play 更新身份与后台持续 VNC 操控金融应用的异常上下文，即刻阻断会话并指引清理。

## 5. 一手验证来源

- [Android Banking Trojan Antidot Disguised as Google Play Update - Dark Reading](https://www.darkreading.com/endpoint-security/android-banking-trojan-antidot-disguised-as-google-play-update)
