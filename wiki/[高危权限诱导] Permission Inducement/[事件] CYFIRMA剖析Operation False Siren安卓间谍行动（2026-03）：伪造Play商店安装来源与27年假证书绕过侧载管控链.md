# CYFIRMA剖析Operation False Siren安卓间谍行动（2026-03）：伪造Play商店安装来源与27年假证书绕过侧载管控链

- **追踪批次**：`Hop-193A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-03-09
- **§0 准入自检**：具备完整App/界面诱骗环节（Operation False Siren侧载投递器通过运行时Hook伪造Google Play Store安装来源包名、并在classes17.dex中伪造27年有效期X.509签名证书绕过企业MDM、系统安全检查与银行App反侧载策略，释放12MB间谍载荷），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

CYFIRMA于2026年3月披露名为“Operation False Siren”的Android高隐蔽间谍软件行动。该行动的投递器专门针对Android“安装来源溯源”和“受限设置/反侧载校验”构建了双层运行时伪装机制：一方面通过XOR混淆方法名拦截安装来源查询接口，对外谎称自身由Google Play Store安装，绕过企业MDM安全策略、系统安全检查以及拒绝在侧载环境下运行的银行App风控；另一方面在独立DEX（`classes17.dex` / `SigningInfo.java`）中硬编码Base64伪造的27年有效期X.509证书（2025-06-24至2052-11-09），同时Hook旧版`getApkContentsSigners()`与Android P+ `getSigningCertificateHistory()`伪造签名校验结果，随后从`assets/umgdn`逐块释放12MB间谍载荷并动态载入。

## 2. 端侧四阶段交互链

1. **非官方渠道侧载伪装投递器**：受害者受钓鱼链接或假应用诱导侧载安装携带12MB加密资产`umgdn`的恶意Dropper APK。
2. **运行时伪造Google Play安装来源**：投递器以XOR混淆字符串Hook系统包管理查询，向企业MDM与安全检测返回伪造的Google Play Store安装器包名以规避侧载限制。
3. **双API伪造27年有效期签名证书**：加载`classes17.dex`并拦截`getApkContentsSigners()`与`getSigningCertificateHistory()`，返回伪造X.509证书绕过应用自校验与签名审计。
4. **分块释放12MB间谍载荷执行收割**：通过反射调用`AssetManager.open("umgdn")`按1KB分块写入私有存储并篡改`mAppDir`动态加载主间谍载荷，展开持续监控与权限滥用。

## 3. 核心要点提炼

- 直接瞄准当前主流“互联网侧载来源识别”与银行App反侧载校验，以进程内Hook伪造Play Store来源身份与签名链。
- 兼容Android P之前与之后两套签名校验API，并使用长达27年的伪造X.509证书确保持久不过期。
- 仅依赖应用进程内部自检无法识别此类代理伪装，必须在系统服务层（PackageManagerService / 独立端侧安全引擎）做进程外权威校验。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：在系统特权服务层而非App进程内校验真实`InstallSourceInfo`与APK物理签名块，对`assets`携带数MB异常二进制且含多DEX反射加载逻辑的侧载包直接拦截。
- **HSDR（端侧行为检测）**：捕获应用通过反射访问`AssetManager.open`分块释放大体积私有载荷、篡改`LoadedApk.mAppDir`字段或Hook `PackageManager`动态代理的异常行为。
- **page-tagger（界面语义识别）**：在安装与首次运行界面识别伪装系统安全服务/正规应用的社工引导页与隐藏权限索取提示。
- **3B Agent（端侧智能决策）**：当独立系统层核验结果（真实侧载来源）与进程内声明来源发生冲突时，立即判定为高级逃逸木马并阻断其所有敏感权限申请。

## 5. 一手验证来源

- [OPERATION FALSE SIREN ANDROID SPYWARE CAMPAIGN - CYFIRMA](https://www.cyfirma.com/research/operation-false-siren-android-spyware-campaign/)
