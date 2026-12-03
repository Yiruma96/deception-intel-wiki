---
sha256: a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782
family: "GodFather"
package: "com.motivities.grubroot"
app_name: ""
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-04-06 06:08:18"
analyzed_at: 2026-12-03
---

# [样本剖析] GodFather / com.motivities.grubroot（`a6ed100ae42e`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/](https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/)
- **基础元数据**：文件名 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` | 体积 `4,134,252` B | 标签 `apk, GodFather, signed` | 首次捕获 `2026-04-06 06:08:18`
- **包结构与壳层特征**：应用名 `` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 7 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.motivities.grubroot.selffertility`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.motivities.grubroot.smitten`
- `com.motivities.grubroot.illuviums`
- `com.motivities.grubroot.truthfully`

### Services（前 10 个）
- `com.motivities.grubroot.tatouays`
- `com.motivities.grubroot.Collier`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
