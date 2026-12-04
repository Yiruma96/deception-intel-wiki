# [事件] Octo2 伪装 NordVPN、Zombinder 插件绕受限设置与弱网灰度 VNC 远控木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 意大利、波兰、摩尔多瓦、匈牙利并向欧美/新加坡/澳大利亚扩散
* **涉事软件与样本**：`Octo2`（`NordVPN` `com.handedfastee5` `83eea636c3f04ff1b46963680eb4bac7177e77bbc40b0d3426f5cf66a0c647ae`、`Google Chrome` `117aa133d19ea84a4de87128f16384ae0477f3ee9dd3e43037e102d7039c79d9`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 借 `Zombinder` 捆绑合法应用伪装成 `NordVPN` 或 `Google Chrome` 投放，冷启动诱骗用户安装所谓“附加插件（plugin）”绕过 Android 13+ 受限设置。 | **【Zombinder 诱导安装附加插件】**<br>（一手报告未披露逐字诱骗原话） |
| **2. 诱导进入/下载** | 经多阶段原生库动态解密加载载荷，采用基于日期的专有 DGA 算法及单次请求独立密钥连回 C2。 | — |
| **3. 端内强迫交互** | 诱导开启无障碍权限后，按 C2 下发的 `block_push_apps` 列表静默拦截银行安全推送通知，并开启 `SHIT_QUALITY` 弱网自适应灰度低码率截屏稳定控机。 | — |
| **4. 盗刷/收割** | 配合覆盖层窃密与低延迟弱网 VNC 完成欧洲多国银行账户端侧盗转。 | — |

### 汇聚信源与样本
* [ThreatFabric: Octo2 — European Banks Already Under Attack by New Malware Variant (2024-09)](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)
