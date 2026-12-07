# [事件] Intelligent CIO 解析 PixRevolution 实时投屏改号链（2026-03）：`MediaProjection` 直播、假加载遮罩与 PIX 收款篡改

- **追踪批次**：`Hop-182A`
- **涉及地区**：拉丁美洲（巴西 PIX 及全球即时支付预警）
- **披露/更新时间**：2026-03-11
- **§0 准入自检**：符合 §0：完整还原伪造应用商店诱骗安装、以功能启用为借口索取无障碍权限、调用 `MediaProjection` API 实时直播屏幕、在 PIX 终局确认前弹出短暂“假加载页面（brief loading screen）”掩护替换收款 PIX 密钥的交互细节。

## 1. 机制与诱骗面综述

2026 年 3 月 11 日，Intelligent CIO LATAM 详细拆解 Zimperium zLabs 披露的 PixRevolution 实时支付劫持链。分析揭示了其极具迷惑性的端侧 UI 掩护手法：木马通过伪造应用商店页面诱导侧载，以正常功能为由骗取 `AccessibilityService` 权限，并利用 Android 原生 `MediaProjection` API 向远端 C2 实时直播屏幕画面。当受害者在银行 App 中发起 PIX 转账并推进至最终确认一步时，远端人工或 AI 操作员瞬间拉起一个极短暂的“系统加载中”覆盖遮罩，在短短数秒内悄然把原收款人 PIX 账户替换为攻击者账户并放行确认，令受害者全程误以为只是正常网络加载延迟。

## 2. 端侧四阶段交互链

1. **入口诱骗（伪造应用商店落地页）**：受害者通过仿冒合法服务的虚假应用商店页面下载并安装恶意 APK。
2. **双高危权限接管（无障碍 + `MediaProjection` 直播）**：应用借正常业务功能幌子诱导授予无障碍服务权限，并开启 `MediaProjection` API 将受害者屏幕实时推流至攻击者 C2 服务器。
3. **短暂假加载遮罩掩护（最终确认前卡点）**：远端操作员借实时画面紧盯金融操作，待受害者走完 PIX 转账流程抵达最终确认前，迅速投放短暂的“加载中”遮罩层掩盖界面变化。
4. **秒级替换收款 PIX 账户并完成清算**：在遮罩背后通过无障碍注入指令修改收款人 PIX 标识并确认提交，随后撤除遮罩展示“转账成功”，资金瞬间落入黑产账户。

## 3. 核心要点提炼

- **“短暂加载遮罩”比长时间黑屏更难引起警觉**：1–3 秒的加载提示完全符合用户对银行网络请求的日常预期，极大降低了交易现场识破率。
- **`MediaProjection` 直播 + 无障碍秒级注入构成即时支付杀手锏**：随着全球即时支付体系（PIX、UPI、FedNow 等）普及，该模式具备极强跨地域复制风险。
- **传统事后凭据检测与静态覆盖库全面失效**：全程无假登录页、无异地登录，防线必须内嵌至支付确认交互流本身。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截具备 `MediaProjection` 投屏与无障碍动态输入注入双能力的非官方侧载工具，建立拉美即时支付劫持木马静态基线。
- **HSDR（高危行为动态审计）**：在支付确认页面强制开启防录屏标志（`FLAG_SECURE`）并阻断第三方应用同时持有活跃 `MediaProjection` 会话与叠加透明/加载悬浮窗。
- **page-tagger（端侧界面意图分类）**：精准识别银行转账确认页上方突现的第三方“正在加载/请稍候”微时长覆盖弹窗，标记为支付篡改遮罩。
- **3B Agent（端侧多模态语义研判）**：监控支付确认前后收款账号字段在无真实手指触摸事件下发生的突变，叠加录屏流活跃信号立即拦截转账。

## 5. 一手验证来源

- [PixRevolution android trojan hijacks Brazil's PIX payments through real-time screen surveillance - Intelligent CIO](https://www.intelligentcio.com/latam/2026/03/11/pixrevolution-android-trojan-hijacks-brazils-pix-payments-through-real-time-screen-surveillance/)
