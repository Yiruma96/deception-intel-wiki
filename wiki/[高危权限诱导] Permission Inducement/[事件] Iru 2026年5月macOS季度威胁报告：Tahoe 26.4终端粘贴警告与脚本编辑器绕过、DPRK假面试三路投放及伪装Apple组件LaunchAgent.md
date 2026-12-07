# [事件] Iru 2026年5月macOS季度威胁报告：Tahoe 26.4终端粘贴警告与脚本编辑器绕过、DPRK假面试三路投放及伪装Apple组件LaunchAgent

- **追踪批次**：`Hop-160B`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：Iru（原Kandji研究团队）2026-05-12季度威胁报告全景梳理macOS三大高危诱骗趋势：macOS Tahoe 26.4上线终端粘贴警示后ClickFix立即切换Script Editor协议深链绕过、DPRK Contagious Interview三路投放（假修摄像头ClickFix/npm/VS Code任务）以及MiniRAT伪装Apple组件LaunchAgent持久化（M2+M3+M4）。

## 1. 机制与诱骗面综述

依据Iru 2026年5月12日发布的《Iru Quarterly Threat Report: May 2026》：2026年第二季度macOS威胁由ClickFix社工诱骗、朝鲜假面试行动与供应链投毒三线共振驱动。报告重点记录了平台防御与黑产演进的即时博弈：Apple在**macOS Tahoe 26.4**推出终端粘贴警告提示后，AMOS等窃密团伙立即改用URL Scheme唤起Script Editor绕过新防线，并配合假CAPTCHA、假“释放磁盘空间”、恶意广告仿冒ChatGPT/Atlas浏览器下载及假音乐插件DMG加载器广泛投放；同时DPRK Contagious Interview同步采用“假视频面试修复摄像头ClickFix + 恶意npm编码挑战 + 恶意VS Code工作区任务配置”三路投放BeaverTail、FlexibleFerret、AI辅助零检出窃密木马MonetaStealer及伪装Apple系统组件的Go远控MiniRAT（通过仿Apple命名LaunchAgent持久化）。

## 2. 端侧四阶段交互链

1. 攻击者通过假验证码、假磁盘清理、恶意搜索广告（假ChatGPT/Atlas/音乐插件DMG）或LinkedIn假技术面试三路切入macOS目标 → 2. 为绕过macOS Tahoe 26.4新增的Terminal粘贴警告，ClickFix页面改借URL Scheme拉起Script Editor或利用VS Code恶意工作区任务配置自动执行Shell载荷 → 3. 落地载荷（AMOS、MonetaStealer、FlexibleFerret或MiniRAT）执行反虚拟机检测并弹出假密码框套取系统凭证 → 4. 恶意程序以伪装Apple系统组件名义注册`LaunchAgent`实现重启持久化并加密回传开发者/加密钱包资产

## 3. 核心要点提炼

> macOS Tahoe 26.4终端粘贴警告触发攻击者秒切Script Editor协议深链与VS Code工作区任务自动执行，标志着M3社工诱骗已全面向“无Terminal多宿主执行面”扩散。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR须将ClickFix防线从Terminal扩展至Script Editor、VS Code Tasks及`npm install`生命周期钩子，同时重点审计伪装`com.apple.*`前缀却无Apple合法签名的BTM `LaunchAgent`持久化项；3B Agent应对假AI工具下载与假面试排障指令实时阻断。

## 5. 一手验证来源

- [Iru Quarterly Threat Report: May 2026 - Iru](https://www.iru.com/blog/threat-report-may-2026)
