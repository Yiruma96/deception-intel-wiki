---
sha256: 1ddd5cf16998c29964674f2fd24d57c3d298171adb755228adcc37b92ea38879
family: "UnknownFamily"
package: "com.bluewave.service"
app_name: "ZeninCrack 1.1"
track: 金融欺诈
source: MalwareBazaar
first_seen: "2026-11-16 17:00:50"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.bluewave.service（`1ddd5cf16998`）

- **主归属赛道**：金融欺诈
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/1ddd5cf16998c29964674f2fd24d57c3d298171adb755228adcc37b92ea38879/](https://bazaar.abuse.ch/sample/1ddd5cf16998c29964674f2fd24d57c3d298171adb755228adcc37b92ea38879/)
- **基础元数据**：文件名 `ZeninCrack 1.1.apk` | 体积 `21,622,160` B | 标签 `apk, mamont, signed` | 首次捕获 `2026-11-16 17:00:50`
- **包结构与壳层特征**：应用名 `ZeninCrack 1.1` | `minSdk=26` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 11 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.template.shellapp.MainActivity`
- `com.template.shellapp.AboutActivity`
- `com.template.shellapp.SettingsActivity`

### Services（前 10 个）
- `com.template.shellapp.services.BlockVpnService`
- `com.template.shellapp.services.SyncService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, cvv, install, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `1ddd5cf16998c29964674f2fd24d57c3d298171adb755228adcc37b92ea38879.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
