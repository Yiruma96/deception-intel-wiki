# [事件] Apple官方LocalAuthentication（LAContext与LARight与LASecret）认证边界：Secure Enclave布尔隔离对抗自绘假密码框窃密

- **追踪批次**：`Hop-157B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档LocalAuthentication明确了LAContext/LARight/LASecret架构下生物模板与凭据校验完全封闭于Secure Enclave且应用仅接收布尔结果的安全边界，直接暴露了AMOS/Poseidon等macOS窃密木马通过osascript或AppKit自绘假密码框套取明文登录密码的M4本质。

## 1. 机制与诱骗面综述

依据Apple Developer官方《LocalAuthentication》规范：macOS上的正规本地身份认证由`LAContext`、`LARight`与`LASecret`等接口交由系统与Secure Enclave安全隔区完成；调用方应用只需声明认证策略（Policy）与业务理由文案（localizedReason），系统便负责弹出受保护的Touch ID或系统凭据认证窗口，应用自身永远无法接触到底层生物特征数据或用户输入的明文系统密码，最终仅能收到代表验证通过与否的布尔结果或解锁受保护的`LASecret`。与此截然相反，在野macOS信息窃密木马（如Atomic Stealer/AMOS、Banshee、Poseidon等）的核心诉求正是获取用户明文登录密码以离线解密Chrome/Keychain凭证，因此必然绕开`LocalAuthentication`，转而利用`osascript display dialog ... with hidden answer`或伪造AppKit模态窗弹出仿系统密码框强行收集明文口令。

## 2. 端侧四阶段交互链

1. 受害者运行假DMG安装器或伪装为系统更新/办公软件的macOS恶意二进制，攻击者需获取明文系统登录密码以执行`dscl`验证并解密钥匙串 → 2. 恶意程序绕过无法吐出明文的`LocalAuthentication`框架，改用`osascript`系统图标对话框或自绘仿系统鉴权窗弹出“系统偏好设置/辅助工具需要您的密码以继续” → 3. 受害者误以为是正规系统Touch ID/密码校验而键入明文登录密码，恶意程序立即调用`dscl /Local/Default -authonly`循环校验真伪直至拿获正确明文 → 4. 拿到真实密码后，木马迅速导出登录钥匙串、浏览器Cookie及桌面加密货币钱包文件并打包回传C2

## 3. 核心要点提炼

> 正规`LocalAuthentication`严格执行Secure Enclave布尔隔离且绝不向应用返回明文密码，凡非系统授权进程却通过`osascript`或自绘文本框收集macOS系统密码的行为均为高危M4窃密诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应强拦截任何由非交互式恶意子进程拉起的`osascript display dialog ... with hidden answer`密码输入弹窗及紧随其后的`dscl -authonly`密码试探行为；page-tagger与3B Agent需核验弹出密码框的宿主进程签名与窗口归属，发现仿冒系统鉴权图标与文案的第三方自绘密码框立即阻断并冻结进程。

## 5. 一手验证来源

- [LocalAuthentication | Apple Developer Documentation](https://developer.apple.com/documentation/localauthentication)
