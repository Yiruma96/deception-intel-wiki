# [事件] MITRE ATT&CK收录KoSpy朝鲜APT37安卓间谍软件（S9048，2026-10更新）：伪装Kakao Security与文件管理器借无障碍记录击键与动态插件窃密

- **追踪批次**：`Hop-163A`
- **涉及地区**：东亚/全球（韩语及英语用户）
- **披露/更新时间**：2026-10
- **§0 准入自检**：MITRE ATT&CK 2026-10-26更新移动软件词条S9048（KoSpy，关联朝鲜APT37/Kimsuky基础设施）：上架Google Play与Apkpure伪装File Manager、Software Update Utility与Kakao Security（展示假系统权限弹窗），通过Firebase Firestore拉取C2并动态加载插件，滥用无障碍记录击键及窃取短信、通话记录、录音与本地文件（A1+A4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《KoSpy, Software S9048》（2026年9月建档、2026年10月26日更新）：KoSpy是自2022年3月起持续活跃并面向韩语及英语用户的国家级Android间谍软件，曾同时通过Google Play与第三方商店Apkpure分发，伪装为“File Manager”“Software Update Utility”与“Kakao Security”等高信任工具（其中假Kakao Security直接展示高仿系统权限请求窗反复索权）。KoSpy从Firebase Firestore获取AES/Base64加密配置后按需动态加载间谍插件，全面覆盖`T1417.001`无障碍击键记录、`T1429`环境录音、`T1430`定位追踪、`T1420`本地文件遍历及`T1636.002`通话记录/短信窃取。

## 2. 端侧四阶段交互链

1. 受害者从Google Play或Apkpure下载伪装为“Kakao Security”或“系统更新工具”的KoSpy双语APK → 2. 应用启动后展示仿系统权限引导窗，诱导用户授予无障碍服务、存储、麦克风、定位与通话/短信等一揽子高危权限 → 3. KoSpy经Firebase Firestore解密获取二阶段C2地址并动态下载窃密插件，规避初始APK静态查杀 → 4. 恶意插件借助无障碍持续记录全机击键输入，并将录音、文件、定位与短信通话记录经硬编码AES加密回传

## 3. 核心要点提炼

> MITRE ATT&CK S9048将KoSpy的“假安全/更新工具仿冒 + Firebase配置动态加载插件 + 无障碍击键窃密”标准化为APT级移动间谍诱权样本基准。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中重点核查仿冒知名安全软件（如Kakao Security）或系统更新器且内嵌Firebase动态配置拉取与插件加载逻辑的APK；HSDR需拦截非正规辅具应用注册无障碍击键监听并伴随后台静默录音与大批量文件打包的行为。

## 5. 一手验证来源

- [KoSpy, Software S9048 - MITRE ATT&CK](https://attack.mitre.org/software/S9048/)
