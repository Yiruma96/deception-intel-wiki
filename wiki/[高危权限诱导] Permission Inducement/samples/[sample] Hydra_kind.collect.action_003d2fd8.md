---
sha256: 003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982
family: "Hydra"
package: "kind.collect.action"
app_name: "HD Video Player"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-19 11:52:15"
analyzed_at: 2026-12-03
---

# [样本剖析] Hydra / kind.collect.action（`003d2fd8ef8f`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/](https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/)
- **基础元数据**：文件名 `49251_Video_Player.apk` | 体积 `4,817,489` B | 标签 `apk, bankbot, banker, dropper, hqwar, Hydra, signed` | 首次捕获 `2024-07-19 11:52:15`
- **包结构与壳层特征**：应用名 `HD Video Player` | `minSdk=19` / `targetSdk=24` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 19 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `deal.average.off.UTmEgQzJwZlKnNoIdMcUxBm`
- `deal.average.off.SCaSdTfQfQoPrJsHiEgApKeSyTsOhBrKuXdCoHzYsOy`
- `deal.average.off.EXcAwEsRyXxHgJlEh`
- `deal.average.off.GMtYaKrEzHcAnAmLdRmQz`
- `deal.average.off.DFeQpIiBzQnBhCsZiOrWpOkQpHkRxCsRoItXeCjNnRjNaNdEtXhRlYd`
- `deal.average.off.NOuKfFoGeZcGi`
- `deal.average.off.BElEeCpTmBdEwAp`
- `deal.average.off.core.injects_core.Screen`
- `deal.average.off.DCyUbKeQwSyDqSbUrLkMgMdOgNuRiIuUpPwPiDkPtYdUiOpDnHoOwKt`
- `deal.average.off.bot.sms.ComposeSmsActivity`
- `deal.average.off.UJnQnLpBlWtJzFkWyGfBeCcCfBtNtErAePdNjMmOmBcJkHlTiCr`
- `deal.average.off.FAyJlNiRmQtCqMuTiXoJzIrFqZxDiZgQbSd`

### Services（前 10 个）
- `deal.average.off.core.PeriodicJobService`
- `deal.average.off.bot.components.injects.system.InjAccessibilityService`
- `deal.average.off.bot.sms.HeadlessSmsSendService`
- `deal.average.off.core.injects_core.Worker`
- `deal.average.off.bot.components.socks5.Socks5ProxyService`
- `deal.average.off.bot.components.screencast.ScreencastService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, seed, install, overlay, security, verify, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
