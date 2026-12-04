# [事件] Medusa Reborn 精简权限假体育流媒体与全屏黑屏 VNC 银行木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2025 · 土耳其、意大利、法国、西班牙、英国、美国、加拿大（下辖 5 个活跃僵尸网络）
* **涉事软件与样本**：`Medusa Reborn`（伪装 `4K Sports` `appcodetest.stufioa.sporrrtv`、`Purolator`、`Chrome Güncelleme`、`İnat TV PRO`，Cleafy MD5 `b9ee66c96b110622f4608581e77b0e4d`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Smishing 短信钓鱼或非官方 Dropper 假更新诱导侧载假体育直播（`4K Sports`）、快递或浏览器更新包。 | **【假体育直播与系统更新包名】**<br>（一手报告未披露逐字弹窗原话） |
| **2. 诱导进入/下载** | **轻量化权限隐蔽诱导**：大幅削减 Manifest 声明（移除相机、麦克风、GPS、通讯录等高敏项以躲避风控），仅集中诱导开启无障碍服务与广播 SMS。 | — |
| **3. 端内强迫交互** | 经 Telegram/Twitter 公开资料页解析 WSS C2，精简出 `setoverlay`、`permdrawover`、`destroyo` 等核心指令；作案时下发 `setoverlay` **绘制全屏黑屏遮罩盖住用户视线**。 | — |
| **4. 盗刷/收割** | 在黑屏掩护下通过实时 VNC 投屏与无障碍自动点击在受害者本机直接操作网银完成端侧欺诈转账（ODF）。 | — |

### 汇聚信源与样本
* [Cleafy Labs: Medusa Reborn — A New Compact Variant Discovered (2024-06)](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)
