# [事件] Zimperium披露RatHat AI驱动安卓银行木马（2026-09）：SessionInstaller绕过受限设置、AI解析XML坐标模拟点击与ADB自启无障碍链

- **追踪批次**：`Hop-159A`
- **涉及地区**：全球
- **披露/更新时间**：2026-09
- **§0 准入自检**：Zimperium 2026-09-16深度报告披露AI赋能安卓银行木马RatHat：借原生SessionInstaller绕过Android受限设置（A2），利用AI实时解析屏幕XML文本并计算目标中心坐标驱动合成点击，且通过扫描本地ADB端口阶梯执行settings put secure accessibility_enabled 1实现无障碍持久化（A1+A6）。

## 1. 机制与诱骗面综述

依据Zimperium 2026年9月16日发布的《RatHat: AI-Powered Mobile Threat is Here for Your Credentials & Bank Accounts》分析报告：RatHat将多层次抗分析与AI自动化UI操控融为一体。在权限突破环节，其Dropper利用原生`SessionInstaller` API绕过Android 13+受限设置（Restricted Settings）对无障碍服务的拦截；在持久化阶段，一旦条件允许便通过扫描本地ADB端口阶梯（ADB port ladder）发送`settings put secure accessibility_enabled 1`强行维持无障碍开启并保活本地服务；在交互劫持阶段，RatHat引入AI模型解析前台窗口的真实XML文本并输出JSON中心坐标与`SCROLL_DOWN`等导航指令，动态驱动合成点击完成跨银行App的自适应转账，无需针对每家银行硬编码UI坐标；此外样本内置容器篡改、Manifest Bomb、DEX字节码投毒与6重反调试（JDWP、`TracerPid`、Frida 27042端口、Xposed/QEMU检测）。

## 2. 端侧四阶段交互链

1. 恶意Dropper通过社工链接诱导用户侧载安装，随后利用原生`SessionInstaller`分阶段安装核心RatHat载荷以规避Android受限设置阻断 → 2. 核心木马诱导用户开启无障碍服务（或借无线ADB通道执行`settings put secure accessibility_enabled 1`），并持续心跳保活防关闭 → 3. 受害者打开网银或钱包时，RatHat借助无障碍服务提取页面XML结构交由AI实时计算目标按钮中心坐标与滚动指令 → 4. 恶意服务按AI返回的精确坐标自动执行合成点击与输入，配合屏流窃取凭据并静默转移资金

## 3. 核心要点提炼

> RatHat以`SessionInstaller`突破A2受限设置，并以AI动态解析XML坐标替代传统硬编码点击脚本，使A1无障碍木马具备跨机型、跨金融App零适配自动劫持能力。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中重点识别容器篡改、Manifest Bomb与`SessionInstaller`二次释放载荷的Dropper指纹；HSDR需拦截非白名单无障碍服务高频dump金融应用XML节点树并紧随坐标合成点击（`dispatchGesture`）的机器化节奏，同时严防本地回环ADB端口异常执行`settings put secure accessibility_enabled 1`。

## 5. 一手验证来源

- [RatHat: AI-Powered Mobile Threat is Here for Your Credentials & Bank Accounts - Zimperium](https://zimperium.com/blog/rathat-ai-powered-mobile-threat-is-here-for-your-credentials-bank-accounts)
