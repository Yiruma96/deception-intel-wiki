# [事件] Medusa V3、BingoMod、CraxsRAT 与 SpyNote 远控木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 欧美、东南亚（马来西亚等）及全球（Android）
* **涉事软件与样本**：Medusa V3（轻量化变体）、BingoMod、CraxsRAT（`775f7b2ce1861a3ef59f002ccaff76f5e864e2a7125d935281847e5fbf6b5c0b`、`cf4e485ae895d0d65d2d4f051fb8cd577c7be162e53e178e1413e5682fd31a5f`）、SpyNote（`94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过钓鱼短信（Smishing）、仿冒应用商店页、社交平台客服或假冒杀毒/清洁服务广告诱导下载侧载 APK（BingoMod 常伪装为安全查杀工具如 AVG/McAfee 仿冒品；CraxsRAT 在马来西亚常伪装为家政/宠物/购物 App）。 | **【伪装系统或应用更新 / 安全查杀】**<br>「New system software is available, Tap to learn more」 |
| **2. 诱导进入/下载** | 引导用户允许浏览器「安装未知来源应用」完成侧载安装；部分 CraxsRAT 与 SpyNote 变体利用图标隐藏或伪装系统设置图标降低卸载意愿。 | — |
| **3. 端内强迫交互** | 冷启动后立即阻断正常页面流转，反复弹出系统无障碍服务（Accessibility Service）请求页，诱导授予无障碍及设备管理器/悬浮窗权限；授权后木马自动静默点击同意短信、通话记录、录屏（MediaProjection）等其余敏感权限。 | **【安全防护核验 / 系统更新阻断】**<br>以「需开启无障碍权限以启动安全扫描/完成系统软件更新」为由强制引导授权。 |
| **4. 盗刷/收割** | • **设备端实时 VNC 控屏（ODF）**：通过无障碍节点遍历与实时屏幕流，攻击者在受害者手机黑屏或假更新遮罩下直接发起网银转账；<br>• **反取证自毁擦除**：BingoMod 在完成银行资金转移后，调用设备管理器权限强制恢复出厂设置（Factory Reset）以销毁本地证据。 | — |


### 汇聚信源与样本
* [Cleafy: Medusa Reborn — A New Compact Variant Discovered (2024)](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)
* [Cleafy: BingoMod — The New Android RAT That Steals Money and Wipes Data (2024)](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
* [Group-IB: CraxsRAT Targeting Users in Malaysia (2024)](https://www.group-ib.com/blog/craxs-rat-malaysia/)
* [CYFIRMA: SpyNote — Unmasking a Sophisticated Android Malware (2024)](https://www.cyfirma.com/research/spynote-unmasking-a-sophisticated-android-malware/)
