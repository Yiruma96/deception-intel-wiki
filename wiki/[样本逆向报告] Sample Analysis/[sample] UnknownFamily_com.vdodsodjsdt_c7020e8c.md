---
sha256: c7020e8ce4ddae9b7041b43415169e1a5f48abeb9fe57043139e92ac0d4d6d2d
family: "UnknownFamily"
package: "com.vdodsodjsdt"
app_name: "VID_061125_27829"
track: 金融欺诈
source: MalwareBazaar
first_seen: "2026-02-21 19:32:48"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.vdodsodjsdt（`c7020e8ce4dd`）

- **主归属赛道**：金融欺诈
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/c7020e8ce4ddae9b7041b43415169e1a5f48abeb9fe57043139e92ac0d4d6d2d/](https://bazaar.abuse.ch/sample/c7020e8ce4ddae9b7041b43415169e1a5f48abeb9fe57043139e92ac0d4d6d2d/)
- **基础元数据**：文件名 `VID_453420_49955.apk` | 体积 `3,205,858` B | 标签 `android, apk, BankingTrojan, mamont, signed, sms-stealer` | 首次捕获 `2026-02-21 19:32:48`
- **包结构与壳层特征**：应用名 `VID_061125_27829` | `minSdk=24` / `targetSdk=36` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 16 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.vdodsodjsdt.kdjhnx23.Tunvna0Activity`
- `com.vdodsodjsdt.kdjhnx23.Tbacwb1Activity`
- `com.vdodsodjsdt.kdjhnx23.Oqvgjc2Activity`
- `com.vdodsodjsdt.scxhty24.Tnlola0Activity`
- `com.vdodsodjsdt.scxhty24.Qbmpcb1Activity`
- `com.vdodsodjsdt.scxhty24.Cyrsac2Activity`
- `com.vdodsodjsdt.cugvlz25.Egykia0Activity`
- `com.vdodsodjsdt.cugvlz25.Kzmzzb1Activity`
- `com.vdodsodjsdt.cugvlz25.Fnzqgc2Activity`
- `com.vdodsodjsdt.rgyarab26.Oaqdoa0Activity`
- `com.vdodsodjsdt.rgyarab26.Hmwcwb1Activity`
- `com.vdodsodjsdt.rgyarab26.Tywojc2Activity`

### Services（前 10 个）
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `androidx.room.MultiInstanceInvalidationService`
- `com.vdodsodjsdt.HeadlessSmsSendService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `c7020e8ce4ddae9b7041b43415169e1a5f48abeb9fe57043139e92ac0d4d6d2d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
