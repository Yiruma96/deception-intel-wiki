# [事件] Brokewell 同形异义字符假 Chrome 更新、WebView 转储 Cookie 与假锁屏木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2025 · 奥地利（ID Austria 数字认证）与欧洲多国银行及 BNPL 先买后付用户
* **涉事软件与样本**：`Brokewell`（同形字符伪装 `GοοgΙe Chrοme` `jcwAz.EpLIq.vcAZiUGZpK` `d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1`、`ID Austria` `00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过伪造 Chrome 浏览器更新落地页诱骗下载，配合自研 Brokewell Android Loader 绕过 Android 13+ 受限设置。 | — |
| **2. 诱导进入/下载** | 诱导开启无障碍与设备管理员权限，持续采集界面节点、通话记录、定位与环境录音。 | — |
| **3. 端内强迫交互** | 不仅叠加假登录页与 `askLOCKPIN` 假锁屏窃取 PIN，更通过自有 WebView 加载正版登录页并在 `onPageFinished` 回调中直接转储全量会话 Cookie（`/webv/dump-cookies`）；远控时将屏幕亮度与音量归零并覆盖全屏假系统更新遮罩。 | **【`showOVLAY` 假系统更新遮罩原文】**<br>「Android is updating... Please dont turn off device.」 |
| **4. 盗刷/收割** | 远程模拟点击与滑动完成设备端欺诈，并借助窃取的会话 Cookie 跨端接管网银与数字身份。 | — |

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Brokewell` / `jcwAz.EpLIq.vcAZiUGZpK` | `d807070973bde0d8...` | 希腊字母异形字品牌混淆 `GοοgΙe Chrοme` + `NORTHKOREA/PYONGYANG` 自签证书 + `AccSrvc` 无障碍/录屏/假锁屏 PIN + 内置 `toybox` | [查看完整逆向](./samples/%5Bsample%5D%20Brokewell_jcwAz.EpLIq.vcAZiUGZpK_d8070709.md) |

### 汇聚信源与样本
* [ThreatFabric: Brokewell — Do Not Go Broke From New Banking Malware (2024-04)](https://www.threatfabric.com/blogs/brokewell-do-not-go-broke-by-new-banking-malware)
