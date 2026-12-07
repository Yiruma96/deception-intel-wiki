# [事件] Help Net Security 披露 Rokarolla 安卓银行木马（2026-06）：仿冒 Play Protect 投放、217 款金融覆盖与 137 条远控指令链

- **追踪批次**：`Hop-173A`
- **涉及地区**：全球（Zimperium 披露，瞄准 217 款银行与加密货币 App）
- **披露/更新时间**：2026-06-17
- **§0 准入自检**：满足 §0 准入要求：聚焦 Zimperium 披露的 Rokarolla 银行木马——以仿冒 TikTok/Chrome 下载页投放伪装为 Google Play Protect 的投放器，随后诱导开启无障碍/通知/短信，屏蔽来电、静音、关停 Play Protect 并定点覆盖 217 款金融 App。

## 1. 机制与诱骗面综述

2026 年 6 月 17 日，Help Net Security 援引 Zimperium 研究披露新型安卓银行木马 **Rokarolla**，其攻击目标涵盖 **217 款银行与加密货币应用**并支持高达 **137 条远控指令**。该木马通过仿冒 TikTok 与 Google Chrome 的恶意网站引流，首阶段投放器直接伪装为 **Google Play Protect** 官方安全服务以博取受害者信任；释放二阶段主载荷后诱导授予无障碍服务、通知与短信权限，随即自动窃取锁屏凭据、通讯录与短信、屏蔽银行风控回访来电、压制设备声音、关停真实 Google Play Protect，并在受害者打开目标金融应用（如 Imagin 银行）时拉起定制钓鱼覆盖页。

## 2. 端侧四阶段交互链

1. 阶段 1（高仿热门应用与 Play Protect 投放器）：受害者误入假冒 TikTok 或 Chrome 下载站，安装伪装为 Google Play Protect 的首阶段投放器并释出 Rokarolla 主载荷。
2. 阶段 2（核心三权诱导与防御瓦解）：主载荷启动后以常规功能或安全检测名义索取无障碍服务、通知监听与短信权限，随即主动关停系统 Google Play Protect、静音设备并拦截外部来电以阻断银行客服或用户自救。
3. 阶段 3（装机比对与定制覆盖下发）：遍历设备已安装应用并与内置 217 款银行/加密货币目标清单比对，命中后从 C2 拉取对应品牌的高仿 HTML 钓鱼覆盖页。
4. 阶段 4（锁屏与金融凭据全量收割）：同步记录击键、收割锁屏密码并在受害者打开真银行 App 时弹出假登录与银行卡采集页，结合 137 条指令实施完全接管。

## 3. 核心要点提炼

- 以安全服务之名关停真安全服务：投放器伪装成 Google Play Protect 降低用户警觉，得手后再借无障碍反手关闭真正的 Play Protect。
- 屏蔽来电 + 静音双重隔绝：主动拦截来电与压制音量，防止银行反欺诈回访电话或短信提示音惊动受害者。
- 137 条指令高度模块化：兼具锁屏窃取、217 款定向覆盖与全机静默控制能力。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：将“非 Google 官方签名的 Play Protect 仿冒包 + 启用无障碍后尝试关闭系统 Play Protect / 拦截来电 / 静音 + 叠加银行覆盖页”设为高危拦截图谱。
- **HSDR（高敏权限动态收敛）**：禁止非系统签名应用使用 `Google Play Protect` 同名包标与图标，并在安全设置页阻断第三方无障碍服务模拟点击关停防护开关。
- **page-tagger**：精准识别冒充 Google Play Protect 的伪造扫描/激活页以及叠加于 217 款银行/加密钱包之上的非同源登录覆盖层。
- **3B Agent**：串联假安全组件诱导、Play Protect 状态异常变更与金融 App 启动瞬间的顶层覆盖事件，第一时间熔断并告警。

## 5. 一手验证来源

- [Rokarolla Android trojan targets banking and crypto users, enables device takeover - Help Net Security](https://www.helpnetsecurity.com/2026/06/17/rokarolla-android-banking-trojan-device-takeover/)
