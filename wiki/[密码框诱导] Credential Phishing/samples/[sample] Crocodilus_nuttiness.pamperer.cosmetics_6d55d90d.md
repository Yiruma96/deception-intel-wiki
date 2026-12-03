---
sha256: 6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2
family: "Crocodilus"
package: "nuttiness.pamperer.cosmetics"
app_name: "IKO"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-05-29 15:24:40"
analyzed_at: 2026-12-03
---

# [样本剖析] Crocodilus / nuttiness.pamperer.cosmetics（`6d55d90d021b`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2/](https://bazaar.abuse.ch/sample/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2/)
- **基础元数据**：文件名 `IKO.apk` | 体积 `1,961,072` B | 标签 `apk, Crocodilus` | 首次捕获 `2025-05-29 15:24:40`
- **包结构与壳层特征**：应用名 `IKO` | `minSdk=26` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 26 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.unknowing.thermosActivity`
- `nuttiness.pamperer.cosmetics.uFAWABASFEFwvh`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.MRlmQjhjzwF`
- `nuttiness.pamperer.cosmetics.NJWLtIfaF.qZNjmvvzOlM`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.rdmKJuIymoGRaV`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.VjdYBSczMgQj`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.LySOcIBihIQ`
- `nuttiness.pamperer.cosmetics.NAoCWwqxpyor`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.FuZhBIEyzw`
- `com.apple.treeActivity`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.qcdtubatsJj`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.oNVySSUEROdsit`

### Services（前 10 个）
- `nuttiness.pamperer.cosmetics.qrNsfPHktbXX.ARpBKilrFVPX`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.kiTSsznoH`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.AkMYyDUgEerrDn`
- `com.scariness.wrongedService`
- `com.humorist.safenessService`
- `com.flap.decayService`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.rtdzNIjokJIwY`
- `nuttiness.pamperer.cosmetics.dXvjqtFLitYbw`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.dNCGxurzQUjoF`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.XsjZacRzUT`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, otp, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
