# [事件] MITRE ATT&CK Android禁用安全工具规范（T1629.003）：Anubis、Dvmap与FluBot借无障碍与设备管理关停Google Play Protect及VerifyApps

- **追踪批次**：`Hop-165A`
- **涉及地区**：全球
- **披露/更新时间**：2025-10
- **§0 准入自检**：MITRE ATT&CK移动子技术规范T1629.003（Impair Defenses: Disable or Modify Tools）系统记录Anubis、FluBot与Dvmap等Android恶意软件在获取无障碍或设备管理员权限后自动导航关停Google Play Protect（VerifyApps）与规避反诈来电拦截工具的防御瘫痪链及DET0693基线（A1+A3）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Impair Defenses: Disable or Modify Tools (T1629.003)》技术规范：Android安全生态的云端实时查杀（Google Play Protect / `VerifyApps`）与本地安全防护软件是恶意应用落盘后的最大威胁。在野主流银行木马（如Anubis、FluBot、Chameleon、Bazuka等）在诱导用户开启无障碍服务后，首要任务并非立即盗刷，而是先利用无障碍自动打开Google Play商店设置页模拟点击关闭Play Protect扫描开关（或如Dvmap利用提权命令直接关停`VerifyApps`），同时如SpyAgent般探测并规避本机反诈防骚扰安全软件，确保后续二阶段载荷与长期驻留不受云查杀阻断。

## 2. 端侧四阶段交互链

1. 恶意App经侧载落地并诱导受害者授予无障碍服务或设备管理器权限 → 2. 获权瞬间，木马在后台（或借纯黑遮罩掩护）自动拉起Google Play Protect设置界面 → 3. 恶意无障碍服务精准定位“使用Play保护机制扫描应用”开关节点并自动点击关闭及确认停用 → 4. 端侧原生防护被瘫痪后，木马放心拉取完整银行覆盖层与远控插件实施长期盗刷

## 3. 核心要点提炼

> 任何非用户亲手操作的无障碍点击触碰Google Play Protect（`VerifyApps`）开关或安全中心设置页，均属MITRE `T1629.003`最高级别防御破坏告警。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需将Google Play Protect与系统安全中心设为无障碍模拟点击禁区（强制忽略非硬件触摸输入并立即告警），并落实`DET0693`基线对安全防护状态异常关闭事件执行实时核查与恢复提示。

## 5. 一手验证来源

- [Impair Defenses: Disable or Modify Tools, Sub-technique T1629.003 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1629/003/)
