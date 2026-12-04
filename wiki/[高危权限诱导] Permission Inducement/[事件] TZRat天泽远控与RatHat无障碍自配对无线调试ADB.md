# [事件] TZRat（天泽远控）与 RatHat 无障碍自配对无线调试 ADB 提权

* **攻击类型**：高危权限诱导（Android 无障碍服务 → 无线调试 ADB `UID 2000` 提权）
* **活跃时间与地区**：2026-09 至 2026-12 · 全球及华语黑产背景
* **涉事软件与样本**：**TZRat**（中文后台「天泽远控-设备管理系统」，包名含 `tianzeadmin`，`file.apk` / `chrome.apk`，C2 `v3.p9a[.]xyz`，ADB 配对名 `tz-admin@android`）；**RatHat**（Go Agent `liblocal-service.so` + FRP `libmedia_codec.so`，61MB Manifest Bomb，后台自称 BlackCat / Panda Workshop）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段                               | 行为序列与强迫交互模式                                                                                                                                                                    | 真实诱骗原话 / 话术类型                                                            |
| :------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------- |
| **1. 诱导装包与受限设置绕过**               | 伪装 Chrome 等工具侧载；RatHat 借 `SessionInstaller API` 绕过 Android 13–15 受限设置；冷启动弹出 39 种语言或本地化 `svc_config.html` 强索无障碍权限                                                               | **【伪装网络/系统限制】**<br>RatHat 宣称因「due to network restrictions」需开启辅助功能并配合利益诱饵 |
| **2. 全屏遮罩与自动开无线调试**              | 获无障碍后立即盖上假 Chrome 加载页、假系统更新页或「电池电量极低」全屏遮罩；后台由无障碍（RatHat 调用大模型解析 XML 节点定位陌生机型坐标）自动进 `设置 → 关于手机` 连点 7 次版本号开开发者选项并启用无线调试                                                          | —                                                                        |
| **3. 本地 SPAKE2 自配对 ADB 拿 Shell** | 自动点击「使用配对码配对设备」抓取 6 位配对码与端口，内置 `libspake2.so` 通过回环地址与本机 ADB daemon 自配对获取 `UID 2000 (shell)` 权限                                                                                 | —                                                                        |
| **4. 绕过 FLAG_SECURE 窃密与卸载自愈**    | TZRat 静默授予 `WRITE_SECURE_SETTINGS` 并跑 `scrcpy` 无录屏图标静默推流（播 1% 音量 `ka_silence.wav` 保活）；RatHat 读 `/dev/input/*` 硬件触控坐标绕过 `FLAG_SECURE` 窃密，主 App 被卸载后守护进程自动 `pm install -r -g` 重装 | —                                                                        |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `tzrat_stageB_b.apk` | `feaa6fc6fffee78c...` | 静态解包与代码/载荷逆向实证 | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_tzrat_stageB_b.apk_feaa6fc6.md) |

### 汇聚信源与样本
* [ESET Research: Silent takeover - TZRat (2026-12-01)](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens/)
* [Zimperium zLabs: RatHat AI-Powered Mobile Threat (2026-09-16)](https://zimperium.com/blog/rathat-ai-powered-mobile-threat-is-here-for-your-credentials-bank-accounts)
* [Cleafy: From BlackCat to Panda Workshop Behind RATHat (2026-09-28)](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
