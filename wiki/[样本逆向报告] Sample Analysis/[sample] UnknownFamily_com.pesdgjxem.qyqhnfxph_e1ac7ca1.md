---
sha256: e1ac7ca1247773e5842197c2efd96af63178f58db759fe92bc96e6b02b60304b
family: "UnknownFamily"
package: "com.pesdgjxem.qyqhnfxph"
app_name: "Android System"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-01-23 08:36:38"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.pesdgjxem.qyqhnfxph（`e1ac7ca12477`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/e1ac7ca1247773e5842197c2efd96af63178f58db759fe92bc96e6b02b60304b/](https://bazaar.abuse.ch/sample/e1ac7ca1247773e5842197c2efd96af63178f58db759fe92bc96e6b02b60304b/)
- **基础元数据**：文件名 `1.apk` | 体积 `3,201,048` B | 标签 `anatsa, apk` | 首次捕获 `2024-01-23 08:36:38`
- **包结构与壳层特征**：应用名 `Android System` | `minSdk=24` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 17 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.pesdgjxem.qyqhnfxph.util.nidwoanAIOWDbwaiuBa`
- `com.pesdgjxem.qyqhnfxph.util.AUInawiOBFA`
- `com.pesdgjxem.qyqhnfxph.inject.uibwduIABuIaw`
- `com.pesdgjxem.qyqhnfxph.util.InioawndOIADNwaiond`
- `com.pesdgjxem.qyqhnfxph.util.uaiwdBuaiwbdaD`
- `com.pesdgjxem.qyqhnfxph.ioNWOADnaoidWNaod`
- `com.pesdgjxem.qyqhnfxph.opnoPAWNDioaNDW`
- `com.pesdgjxem.qyqhnfxph.KAopneaoniAoiasM`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.pesdgjxem.qyqhnfxph.nawIODnaiowdna`

### Services（前 10 个）
- `com.pesdgjxem.qyqhnfxph.niNOIAdiowanOI`
- `com.pesdgjxem.qyqhnfxph.UIDNwaidobaWIODb`
- `com.pesdgjxem.qyqhnfxph.iaoWNDoianwdoIAWND`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://10.38.162.35:9085`
- `http://127.0.0.1`
- `http://developer.umeng.com/docs/66650/cate/66650`
- `http://image.cnamedomain.com`
- `http://lbs.amap.com/api/android-location-sdk/guide/utilities/errorcode/`
- `http://oss-cn-`
- `http://oss-cn-hangzhou.aliyuncs.com`
- `http://oss.aliyuncs.com`
- `http://xml.org/sax/features/external-general-entities`
- `http://xml.org/sax/features/external-parameter-entities`
- `http://xml.org/sax/features/namespace-prefixes`
- `http://xml.org/sax/features/namespaces`
- `http://xml.org/sax/features/string-interning`
- `http://xml.org/sax/features/validation`
- `http://xmlpull.org/v1/doc/features.html`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, otp, 验证码, seed, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `e1ac7ca1247773e5842197c2efd96af63178f58db759fe92bc96e6b02b60304b.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
