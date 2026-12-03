---
sha256: dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8
family: "Coper"
package: "com.pagethan10"
app_name: "Google Chrome"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-02-28 21:10:40"
analyzed_at: 2026-12-03
---

# [样本剖析] Coper / com.pagethan10（`dc2a780f6abb`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8/](https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8/)
- **基础元数据**：文件名 `Chrome.apk` | 体积 `2,938,129` B | 标签 `apk, coper, FakeChrome, Octo, signed` | 首次捕获 `2026-02-28 21:10:40`
- **包结构与壳层特征**：应用名 `Google Chrome` | `minSdk=23` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 31 项权限）
- `android.permission.CALL_PHONE`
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
- `com.pagethan10.p013h`
- `com.pagethan10.p051l`
- `com.pagethan10.p084c`
- `com.pagethan10.p024i`
- `com.pagethan10.p078w`
- `com.pagethan10.p019x`
- `com.pagethan10.p071u`
- `com.pagethan10.p020f`
- `com.pagethan10.p061e`
- `com.pagethan10.p063j`
- `com.pagethan10.p054i`

### Services（前 10 个）
- `com.pagethan10.p068s`
- `com.pagethan10.p084x`
- `com.pagethan10.p061l`
- `com.pagethan10.p066j`
- `com.pagethan10.p062m`
- `com.pagethan10.p052j`
- `com.pagethan10.p060a`
- `com.pagethan10.p070a`
- `com.pagethan10.p081c`
- `com.pagethan10.p041x`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://gateway.unityads.unity3d.com/v1`
- `https://gateway.unityads.unity3d.com/v1`
- `https://github.com/REAndroid/APKEditor`
- `https://scar.unityads.unity3d.com/v1/capture-scar-signals`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, install, chrome, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
