# [事件] ESET 首发披露阿联酋 ProSpy 与 ToSpy 间谍链（2025-10）：仿冒 Signal 加密插件与假三星商店 ToTok 侧载窃密

- **追踪批次**：`Hop-187A`
- **涉及地区**：阿联酋（UAE）及中东重视隐私通讯的 Android 用户
- **披露/更新时间**：2025-10-02
- **§0 准入自检**：符合 §0：完整还原针对阿联酋隐私敏感用户的专属钓鱼站（`signal.ct[.]ws`、`encryption-plug-in-signal.com-ae[.]net`）虚构“Signal 加密插件”及仿冒 Samsung Galaxy Store 分发 ToTok，诱导手动开启未知来源侧载并窃取文档、媒体、通讯录与聊天备份的端侧诱骗全链。

## 1. 机制与诱骗面综述

2025 年 10 月 2 日，ESET 研究员 Lukáš Štefanko 首发披露两大家族未公开的 Android 间谍软件活动——`Android/Spy.ProSpy` 与 `Android/Spy.ToSpy`，精准瞄准阿联酋（UAE）注重加密通讯隐私的用户群体。两款木马均未上架官方商店，而是借专属钓鱼网站与社工话术诱导手动侧载：`ProSpy` 虚构本不存在的“Signal Encryption Plugin（Signal 加密插件）”或 ToTok 升级包通过 `*.com-ae[.]net` 等地域特征域名分发；`ToSpy` 则高度仿冒 Samsung Galaxy Store 界面诱导手动安装恶意版 ToTok，落地后建立持久化并持续窃取设备敏感文档、媒体、联系人与聊天备份。

## 2. 端侧四阶段交互链

1. **入口诱骗（虚构“Signal 加密插件” / 仿冒 Samsung Galaxy Store）**：攻击者利用阿联酋用户对安全通讯与已下架 ToTok 的刚需，架设专属钓鱼站与高仿三星应用商店引导下载 APK。
2. **绕过官方渠道（诱导手动放行未知来源安装）**：页面以“官方插件仅支持独立包升级”为借口，引导用户在系统设置中开启未知来源安装权限完成侧载。
3. **权限收割与持久化驻留**：安装启动后以增强聊天加密或同步历史记录为名申请存储、联系人与后台运行权限，建立设备常驻监控。
4. **核心私密数据持续回传**：静默收集本地文档、相册媒体、完整通讯录及加密通讯软件的本地聊天备份文件，持续加密上传至仍在活跃运作的 C2 服务器。

## 3. 核心要点提炼

- **借“安全增强插件”反杀隐私敏感群体**：虚构“Signal Encryption Plugin”精准击中注重端到端加密用户的安全焦虑，实现高转化侧载。
- **高仿 Samsung Galaxy Store 填补官方下架空白**：针对已被官方商店下架的 ToTok 应用，伪造厂商官方商店页面极具迷惑性。
- **直取本地聊天备份绕过传输加密**：无需攻破通讯协议，直接从外部存储收割明文/本地备份与文档媒体。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截虚构“Signal Encryption Plugin”及非官方签名 ToTok 侧载 APK，并将 `signal.ct[.]ws`、`encryption-plug-in-signal.com-ae[.]net` 等地域定向钓鱼域名加入黑名单。
- **HSDR（高危行为动态审计）**：监测侧载通讯插件类应用在后台批量枚举并读取其他即时通讯应用备份目录、外部存储文档与全量联系人并外传。
- **page-tagger（端侧界面意图分类）**：识别高仿 Samsung Galaxy Store 的外部网页与宣称“下载独立加密插件提升 Signal 安全”的典型侧载骗局页。
- **3B Agent（端侧多模态语义研判）**：结合“Signal 官方不存在独立加密插件 APK”常识与非商店侧载包批量扫描聊天备份目录的异常行为，即时阻断并告警。

## 5. 一手验证来源

- [New spyware campaigns target privacy-conscious Android users in the UAE - ESET](https://www.eset.com/blog/en/research/new-spyware-campaigns-target-privacy-conscious-android-users-uae/)
