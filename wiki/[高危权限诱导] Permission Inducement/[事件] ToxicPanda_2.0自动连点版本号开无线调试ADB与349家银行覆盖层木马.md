# [事件] ToxicPanda 2.0 自动连点版本号开无线调试 ADB 与 349 家银行覆盖层木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 意大利、葡萄牙、西班牙、法国、中国香港、秘鲁等全球 16 国（349 家金融机构）
* **涉事软件与样本**：`ToxicPanda` 1.0/2.0（伪装 `Chrome`、`VISA`、`99 Spedmart`、`Amore Live`、`MindMate`、`Honey Peach`，Cleafy 样本 MD5 `2f5c4325f77280b2b58be981f9051f04`、`68139c9e7960d3eb956472bdc5ed5ad2`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 经社工钓鱼页或 AWS S3 存储桶侧载 Dropper；2.0 版通过 WebView 展示高仿安装器界面，先诱导授予本地 VPN 权限阻断 Google Play Protect 通信，再解密释放主体载荷。 | — |
| **2. 诱导进入/下载** | 诱导开启无障碍服务与设备管理员权限，并解析多品牌 OEM 规则库（`catAllViewSwitch`）自动适配小米、三星、OPPO、华为设置页点击「Allow」「Don't Optimize」加入电池白名单；监控系统设置防卸载并强制退回主屏。 | **【伪装系统服务强索设备管理员权限】**<br>「System service requires administrator privileges」 |
| **3. 端内强迫交互** | **2.0 新增无线调试 Shell 提权**：利用无障碍自动进入「关于手机」连点 7 次版本号开启开发者选项，开启「无线调试」并抓取弹窗中的 6 位 SPAKE2 配对码与端口，与本机 `127.0.0.1` ADB 配对获取 Shell 权限；同时在 349 家金融应用上弹出全屏「system update」遮罩与透明触摸捕获层窃取 140+ 应用 PIN。 | — |
| **4. 盗刷/收割** | 经 WebSocket 远控发起单笔高达 1 万欧元的即时转账（ODF），并可通过 `admPwd` 强行重置受害者锁屏密码阻止干预。 | — |

### 汇聚信源与样本
* [Cleafy Labs: ToxicPanda — A New Banking Trojan from Asia Hit Europe and LATAM (2024)](https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-banking-trojan-from-asia-hit-europe-and-latam)
* [Bitsight: ToxicPanda — The Android Banking Trojan Targeting Europe (2025)](https://www.bitsight.com/blog/toxicpanda-android-banking-malware-2025-study)
* [Zimperium: The ToxicPanda Never Sleeps — ToxicPanda 2.0 Wireless Debugging & 349 Targets (2026-08)](https://zimperium.com/blog/the-toxicpanda-never-sleeps-toxicpanda-2.0-prepares-its-next-strike-on-mobile)
