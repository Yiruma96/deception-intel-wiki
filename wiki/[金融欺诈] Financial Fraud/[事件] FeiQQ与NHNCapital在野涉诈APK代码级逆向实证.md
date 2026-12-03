# [事件] `com.FeiQQ.FeiQQ` 与 `com.capital.nhn.cap` 在野涉诈 APK 代码级逆向

* **攻击类型**：金融欺诈（单应用任务/投资盘 & 假冒持牌网贷）
* **活跃时间与地区**：2024–2026 · 华语区 / 韩国
* **涉事软件与样本**：`com.FeiQQ.FeiQQ`（VT 仅 1/66 检出，私有网关 `https://www.0nlinepay.com`，波场 TRC-20 `TNPrZmfAiSMdYTV8kU4fcxDeErZWXGBXro` 链上实查 4,335 笔转账）；Lanqu 本机反编译样本 `com.capital.nhn.cap`（FakeSpy_015 家族，仿冒韩国 NHN Capital）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 死信箱动态变脸（NHN Capital）** | `MainActivity` 渲染正规品牌门面；`WebActivity` 异步请求死信箱 `http://www.rainfly.cn/getqq.php?id=3389306867` 解析响应头动态覆写 `Config.LINK`，不发版即可热切涉诈落地页 | — |
| **2. 单应用任务—收益闭环（FeiQQ）** | `ChuanTouAct → ChuanTiLingAct → Usd_Activity` 构成任务大厅、收益看板与充提页面，代码内完全不含微信/支付宝官方商户 SDK | — |
| **3. 绕过官方支付 SDK 与水单改账** | `Usd_Activity` 跳转内置客服聊天页下发动态个人卡或硬编码 TRC-20 地址，强制用户外部转账后从相册上传“转账成功截图”，由后台人工改账面数字，提现时再以验资冻结二次收割 | **【绕过支付风控 / 人工核验】**<br>要求向客服指定个人账户或 TRC-20 地址转账并上传「转账成功截图」 |

### 汇聚信源与样本
* [GitHub AtsermyyRE: com.FeiQQ.FeiQQ 逆向剖析](https://github.com/aalmaz1/AtsermyyRE)
* 关联样本剖析：`wiki/[样本逆向报告] Sample Analysis/[sample] 在野涉诈APK代码级逆向实证_FeiQQ与NHNCapital.md`
