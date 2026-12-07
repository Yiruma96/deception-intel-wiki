# CERT-In SecuriDropper Android 会话式安装器绕过受限设置 DaaS 链

- **追踪批次**：`Hop 212A`（v8.3.0）
- **涉及地区**：印度及全球（Android 13/14 侧载用户）
- **披露/更新时间**：2026-11-13
- **所属子类**：`A2（Session-Based 安装器绕过 Android 受限设置 + 动态 Reinstall 诱导）`（Android）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

印度国家计算机应急响应小组（CERT-In）病毒预警 `CIVA-2024-2174` 详细披露了 Dropper-as-a-Service（DaaS）平台 SecuriDropper 的两阶段受限设置绕过机制。针对 Android 13+ 对侧载 APK 封禁无障碍与通知监听权限的“受限设置（Restricted Settings）”防护，SecuriDropper 先以无害合法工具外衣落地，向用户索取“读写存储”与“安装/删除应用包”权限，随后按设备语言与地区动态生成本地化“Reinstall（重新安装）”引导界面，调用模拟正规应用商店的 `PackageInstaller` 会话式（session-based）安装接口部署二阶段银行/间谍木马，从而直接豁免受限设置拦截。

## 2. 端侧四阶段交互链

1. 【阶段1·无害伪装 Dropper 落地】攻击者将一阶段 Dropper 伪装为常规工具或系统组件分发给受害者，以极少权限声明降低安装与上架/侧载戒心。
2. 【阶段2·索取安装包权限与动态多语言诱导】启动后申请“安装/删除应用包（`REQUEST_INSTALL_PACKAGES`）”及存储权限；若检测到二阶段未落地，立即根据设备系统语言与地理位置动态渲染本地化提示页，催促用户点击“Reinstall（重新安装）”。
3. 【阶段3·会话式安装器绕过受限设置】用户点击后，Dropper 从远端服务器拉取二阶段银行木马或间谍载荷，并通过 Android `PackageInstaller.Session` 会话式 API 完成安装，使系统误判其来自可信商店安装源而跳过受限设置封锁。
4. 【阶段4·移交控制权并畅通申请无障碍/通知监听】二阶段主载荷启动后直接顺利引导用户开启无障碍服务与通知监听权限，实施金融凭据窃取与远控接管。

## 3. 核心要点提炼

- 系统性工业化了“Dropper-as-a-Service + 会话式安装器（Session-Based Installer）”绕过 Android 13/14 受限设置的攻击范式。
- 具备按设备语言与地区动态适配“Reinstall”社工引导界面的能力，大幅提升跨地区受害者的二阶段安装点击转化率。
- 由于一阶段包体自身不申请无障碍或通知监听权限，仅靠单一 APK 静态权限规则极易漏检，必须监控跨阶段安装父子链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：在静态与安装前置风控中识别非官方商店来源应用声明 `REQUEST_INSTALL_PACKAGES` 且内置动态多语言“重新安装/组件修复”界面模板的 Dropper 特征。
- **HSDR（端侧运行时行为审计）**：追踪 `PackageInstaller.Session` 安装来源 UID：若父安装器本身为非商店侧载包，则强制将受限设置（Restricted Settings）标记继承至其安装的所有二阶段子包。
- **page-tagger（界面与话术语义识别）**：对“组件缺失请点击 Reinstall/重新安装”“一键修复应用版本”类诱导触发二次安装弹窗的界面进行高危语义标注。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到侧载应用申请安装未知应用并试图通过本地会话拉起第二个高危权限 APK 时，立即阻断二次安装并提示“该应用正尝试借二阶段安装绕过系统受限设置保护”。

## 5. 一手验证来源

- [CERT-In Virus Alert CIVA-2024-2174 — SecuriDropper Dropper-as-a-Service](https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVA01&VACODE=CIVA-2024-2174)（收录日期：2026-12-08）
