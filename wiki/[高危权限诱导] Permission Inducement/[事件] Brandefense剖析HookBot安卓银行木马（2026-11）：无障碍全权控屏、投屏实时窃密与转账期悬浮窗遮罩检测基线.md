# [事件] Brandefense剖析HookBot安卓银行木马（2026-11）：无障碍全权控屏、投屏实时窃密与转账期悬浮窗遮罩检测基线

- **追踪批次**：`Hop-159A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：Brandefense 2026-11-22威胁解析报告《HookBot: Android Banking Trojan Explained and Detected》拆解了HookBot在野滥用无障碍服务控屏、在金融转账关键窗口并发拉起屏幕投影与悬浮窗叠加（Overlay）的A1+A5+A6三联诱骗模型，明确了转账期并发风险信号检测基线。

## 1. 机制与诱骗面综述

依据Brandefense 2026年11月22日发布的《HookBot: Android Banking Trojan Explained and Detected》分析：HookBot作为活跃的Android银行木马家族，其核心威胁在于将“无障碍服务完全控制 + 实时屏幕投影（Screen Projection） + 转账期动态悬浮窗遮罩（Overlay）”编织为同步闭环。木马首先伪装为常规工具诱导用户开启无障碍服务以自批后续权限，当受害者打开银行App进入登录或转账环节时，HookBot一方面弹出伪造登录/升级遮罩层阻断用户视线并套取密码，另一方面通过投屏与无障碍远控在遮罩下方实时操作真实银行界面完成非法转账。报告指出，金融与端侧防护必须把“转账会话期间存在活跃无障碍服务、屏幕投影或悬浮窗覆盖”作为必检高危信号。

## 2. 端侧四阶段交互链

1. 仿冒常用工具的HookBot APK诱导受害者完成侧载并在启动页以“开启智能辅助/防闪退”为由引导授予无障碍服务权限 → 2. 获取无障碍权限后，HookBot自动点击放行悬浮窗与屏幕投影权限，建立隐蔽远控与遮罩能力 → 3. 受害者打开网银发起转账或查账瞬间，木马立即弹出假认证/假维护悬浮窗遮挡真实操作，并同步开启投屏流向攻击者回传画面 → 4. 攻击者在虚假遮罩掩护下借无障碍点击直接篡改收款人与转账金额完成盗刷

## 3. 核心要点提炼

> 金融转账窗口期内同时出现活跃无障碍服务、屏幕投影或悬浮窗覆盖是HookBot等现代Android银行木马最稳定的三联运行时检测特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应在检测到金融/支付App处于转账或登录前台时，立即审计并阻断非白名单无障碍服务节点读取、活跃`MediaProjection`投屏会话与全屏/半透明Overlay遮罩；SG与3B Agent需对新装应用借助无障碍自动点击授权弹窗（L3/L4自批链）实施即时冻结。

## 5. 一手验证来源

- [HookBot: Android Banking Trojan Explained and Detected - Brandefense](https://brandefense.io/odin-research/what-is/hookbot/)
