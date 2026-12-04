# [事件] Hydra 极简权限商店下载器与 Tor 洋葱隐匿银行覆盖层木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2022–2024 · 欧洲（西班牙、德国、奥地利）、哥伦比亚与美国金融用户
* **涉事软件与样本**：`Hydra` 下载器（`Document Manager` `com.anatolijserba.docscanner` `70b9e0094ccb6a3e47bcb6fe66946dea4c233b5a6e9d7c5de29bfd852666a235`、下载超 1 万次；`Nano Cleaner` `d5ac8e081298e3b14b41f2134dae68535bcf740841e75f91754d3d0c0814ed42`）、载荷 `doc_hy_0806_obf_3.apk`（`c7300e6de3d9c6f1ad622a1e884f00d43340c381fb87c87514ef3ca2156fdf5b`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 仅申请包含 `REQUEST_INSTALL_PACKAGES` 在内的极少数权限，伪装成文档扫描器或清理工具（`Document Manager`、`QuickScan`）轻松上架 Google Play。 | **【伪装文档扫描工具弹出强制更新框】**<br>（一手报告以流程图与截图呈现，未披露逐字原话） |
| **2. 诱导进入/下载** | 安装后弹出伪造应用更新对话框，诱导用户开启「允许安装未知来源应用」，从 `trackerpdfconnect.com` 拉取加壳 `Hydra` 主体 APK 安装。 | — |
| **3. 端内强迫交互** | 主体诱导开启无障碍服务并利用其阻断用户进入设置页卸载，同时通过内置 Tor 代理（`.onion`）隐匿解析真实 C2 地址；命中银行与加密应用即弹出覆盖层窃取凭据、锁屏 PIN、短信 OTP 与 Cookie。 | — |
| **4. 盗刷/收割** | 结合远控模块（RAT）在受害者设备上直接实施端侧欺诈转账（ODF）。 | — |

### 汇聚信源与样本
* [Cyble: Fake Document Manager App Downloading Hydra Banking Trojan via Play Store](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store/)
* [ThreatFabric: Mobile Threat Landscape Update — Hydra Modular Banker](https://www.threatfabric.com/blogs/h1-2022-mobile-threat-landscape)
