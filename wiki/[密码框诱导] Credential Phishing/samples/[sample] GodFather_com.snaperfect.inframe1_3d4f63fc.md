---
sha256: 3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d
family: "GodFather"
package: "com.snaperfect.inframe1"
app_name: "MYT Müzik"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2024-02-29 14:36:26"
analyzed_at: 2026-12-03
---

# [样本剖析] GodFather / com.snaperfect.inframe1（`3d4f63fc88ec`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/](https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/)
- **基础元数据**：文件名 `base.apk` | 体积 `4,628,592` B | 标签 `apk, GodFather, signed` | 首次捕获 `2024-02-29 14:36:26`
- **包结构与壳层特征**：应用名 `MYT Müzik` | `minSdk=26` / `targetSdk=31` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 24 项权限）
- `android.permission.BIND_ACCESSIBILITY_SERVICE`
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.snaperfect.inframe1.monogenesymethanating`
- `com.snaperfect.inframe1.Activitys.pasteurellasstomatocace`
- `com.snaperfect.inframe1.Activitys.anticulariamossinwoven`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.snaperfect.inframe1.Activitys.causerperiosteal`
- `com.snaperfect.inframe1.Activitys.SeanPolystictus`
- `com.snaperfect.inframe1.Activitys.iceboundundevelopmentally`
- `com.snaperfect.inframe1.Activitys.gnomidefibrolitic`
- `com.snaperfect.inframe1.Activitys.calamaroidblennometritis`
- `com.snaperfect.inframe1.Activitys.estriatealkaligen`
- `com.snaperfect.inframe1.Activitys.nonserialityqindar`
- `com.viber.voip.MediaProjectionRequestActivity`

### Services（前 10 个）
- `com.snaperfect.inframe1.Services.faithkeepingmistfall`
- `com.snaperfect.inframe1.Services.indisposingcinnamonwood`
- `com.snaperfect.inframe1.Services.granulocytopoiesisunmetamorphic`
- `com.snaperfect.inframe1.linenshyperlogicality`
- `com.viber.voip.InputService`
- `com.viber.voip.MainService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, 密码, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
