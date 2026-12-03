---
sha256: b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451
family: "Chameleon"
package: "com.stub"
app_name: "Employee CRM"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-09-27 19:22:43"
analyzed_at: 2026-12-03
---

# [样本剖析] Chameleon / com.stub（`b8ea74902684`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451/](https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451/)
- **基础元数据**：文件名 `Employee CRM.apk` | 体积 `3,162,578` B | 标签 `Android, apk, banking, Chameleon, dropper, signed` | 首次捕获 `2024-09-27 19:22:43`
- **包结构与壳层特征**：应用名 `Employee CRM` | `minSdk=24` / `targetSdk=31` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 2 项权限）
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.stub.webview.MainActivity`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://crmlogin.info`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, install, chrome`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
