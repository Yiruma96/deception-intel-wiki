# [事件] Android官方FileIntegrityManager与fs-verity文件完整性接口（2026-08更新）：内核级只读校验与isAppSourceCertificateTrusted废弃边界

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-08
- **§0 准入自检**：Android官方FileIntegrityManager API参考（2026-08-03更新）明确了API 30引入的fs-verity（APK Verity）内核级文件完整性校验能力，以及API 35正式废弃isAppSourceCertificateTrusted()（恒返false）与API 34对SDK Runtime的访问限制，为识别恶意插件/热更新包二次篡改与假完整性校验话术提供基线。

## 1. 机制与诱骗面综述

依据Android Developers官方《FileIntegrityManager》规范（2026-08-03更新）：Android自API 30起通过`FileIntegrityManager`暴露内核`fs-verity`（`isApkVeritySupported()`）能力，对受保护的APK及其只读资产执行透明的块级Merkle树完整性校验，防止恶意代码在安装后篡改二进制或动态载荷；同时自API 34起限制SDK Runtime调用，并在API 35起正式废弃`isAppSourceCertificateTrusted(X509Certificate)`（该接口现恒返回`false`）。在野A2侧载 dropper 与多阶段无障碍木马常在首次过审或侧载安装干净壳包后，通过界面弹窗谎称“安全组件校验未通过，正在拉取官方补丁”，实则绕过受`fs-verity`保护的只读APK区，向可写目录释放未校验DEX/SO载荷再诱导开启无障碍服务。

## 2. 端侧四阶段交互链

1. 攻击者通过第三方下载页或仿冒应用商店诱导用户侧载安装外观无害的“轻量壳App” → 2. 应用启动后弹出伪造的“文件完整性校验提示：核心安全模块需在线更新，请勿退出”，掩盖后台拉取恶意二级载荷的真实意图 → 3. 由于受`fs-verity`保护的主APK不可就地篡改，木马将加密恶意DEX/APK释放至应用私有可写目录或拉起二次侧载安装器 → 4. 二级恶意载荷加载后随即弹出无障碍与通知监听诱导链，完成从干净外壳到全功能木马的变身

## 3. 核心要点提炼

> `fs-verity`确保主APK只读完整，而攻击者借“补丁/完整性修复”话术从可写目录动态加载未受校验载荷或诱导二次侧载，成为A2多阶段Dropper的核心演进路径。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应核查安装APK的`fs-verity`保护状态及对已废弃接口的异常调用；HSDR需严控非系统应用在可写目录动态释放并加载可执行DEX/SO/APK的二次加载行为；page-tagger与3B Agent应对“核心安全模块校验失败，请点击安装补丁包”的弹窗直接判定高危拦截。

## 5. 一手验证来源

- [FileIntegrityManager | API reference - Android Developers](https://developer.android.com/reference/android/security/FileIntegrityManager)
