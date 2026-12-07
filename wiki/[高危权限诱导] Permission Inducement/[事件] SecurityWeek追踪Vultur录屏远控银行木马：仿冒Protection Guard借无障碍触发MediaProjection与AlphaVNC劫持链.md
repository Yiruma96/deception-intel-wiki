# [事件] SecurityWeek 追踪 Vultur 录屏远控银行木马：仿冒 `Protection Guard` 借无障碍触发 `MediaProjection` 与 AlphaVNC 劫持链

- **追踪批次**：`Hop-173A`
- **涉及地区**：全球（ThreatFabric 首次披露，移动端屏幕录制替代 HTML 覆盖的范式转折）
- **披露/更新时间**：2021-07-30
- **§0 准入自检**：满足 §0 准入要求：聚焦 ThreatFabric 披露的 Vultur 银行木马——伪装安全应用 `Protection Guard`，先以覆盖引导骗取无障碍与全部所需权限，再借无障碍识别前台银行 App 触发 `MediaProjection` 录屏与 AlphaVNC/ngrok 远控。

## 1. 机制与诱骗面综述

SecurityWeek 报道 ThreatFabric 披露的安卓银行木马 **Vultur**，标志着移动端金融木马从“纯 HTML 假登录覆盖”向 **“无障碍前景感知 + 实时屏幕录制 + VNC 远控（On-Device Fraud）”** 演进的关键转折。Vultur 伪装为安全防护应用 **`Protection Guard`**，先借助覆盖式引导页诱导用户放行无障碍服务与后续权限；一旦监测到目标银行或加密货币应用进入前台，便立即启动 `MediaProjection` 屏幕录制与击键记录，并集成 `AlphaVNC` 搭配 `ngrok` 隧道穿透 NAT/防火墙，为攻击者提供实时设备画面与远程接管能力。

## 2. 端侧四阶段交互链

1. 阶段 1（安全软件马甲与覆盖式索权）：伪装为 `Protection Guard` 诱导安装，利用引导覆盖层逐步骗取无障碍服务及其他运行所需的高危权限。
2. 阶段 2（无障碍前台金融应用监听）：潜伏后台并持续利用无障碍窗口事件监听当前活跃前台应用包名，精准比对目标银行与钱包列表。
3. 阶段 3（定向触发录屏与 VNC 隧道）：命中目标银行 App 启动瞬间，自动激活 `MediaProjection` 屏幕录制与击键记录，同时借 `AlphaVNC` 与 `ngrok` 打通加密远控隧道。
4. 阶段 4（无 HTML 覆盖下的本机欺诈）：攻击者直接观察真实银行 App 画面获取明文凭据与动态验证码，并在受害者本机直接操控完成资金转移。

## 3. 核心要点提炼

- 绕过传统 HTML 覆盖检测：无需为每家银行维护成百上千套易被识别的仿冒 HTML 注入模板，直接录屏+VNC 通用通吃全部金融与加密 App。
- 内网穿透工具武器化：借合法的 `ngrok` 隧道服务将受控手机上的 VNC 端口直接映射至公网，降低基础设施暴露成本。
- 权限诱导仍依赖覆盖页：尽管窃密改用录屏，但在初始阶段仍利用覆盖引导层来推动用户完成全部权限授权。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“伪装安全工具启用无障碍 + 监听金融 App 启动瞬间拉起 `MediaProjection` 录屏 + 外连 `ngrok` 等隧道域名”的 VNC 远控拦截图谱。
- **HSDR（高敏权限动态收敛）**：在银行/支付 App 前台运行期间强制启用 `FLAG_SECURE` 并在系统层拦截第三方非白名单应用激活 `MediaProjection` 屏幕投射。
- **page-tagger**：识别假冒 `Protection Guard` 等安全防护类马甲包在首屏叠加的诱导授权覆盖层。
- **3B Agent**：综合前台金融切换时序、突发性屏幕录制激活与隧道外连特征，实时中断远控会话并提示用户卸载风险应用。

## 5. 一手验证来源

- [Android Banking Trojan 'Vultur' Abusing Accessibility Services - SecurityWeek](https://www.securityweek.com/android-banking-trojan-vultur-abusing-accessibility-services/)
