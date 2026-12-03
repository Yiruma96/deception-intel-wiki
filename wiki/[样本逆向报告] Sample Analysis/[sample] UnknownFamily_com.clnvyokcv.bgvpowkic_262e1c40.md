---
sha256: 262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c
family: "UnknownFamily"
package: "com.clnvyokcv.bgvpowkic"
app_name: "PDF Reader: Update"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-06-03 13:51:46"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.clnvyokcv.bgvpowkic（`262e1c40fb33`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c/](https://bazaar.abuse.ch/sample/262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c/)
- **基础元数据**：文件名 `12.apk` | 体积 `3,079,086` B | 标签 `anatsa, apk, signed` | 首次捕获 `2024-06-03 13:51:46`
- **包结构与壳层特征**：应用名 `PDF Reader: Update` | `minSdk=31` / `targetSdk=31` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 14 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.clnvyokcv.bgvpowkic.KAopneaoniAoiasM`
- `com.clnvyokcv.bgvpowkic.opnoPAWNDioaNDW`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.clnvyokcv.bgvpowkic.util.AUInawiOBFA`
- `com.clnvyokcv.bgvpowkic.nawIODnaiowdna`
- `com.clnvyokcv.bgvpowkic.util.InioawndOIADNwaiond`
- `com.clnvyokcv.bgvpowkic.inject.uibwduIABuIaw`
- `com.clnvyokcv.bgvpowkic.util.nidwoanAIOWDbwaiuBa`
- `com.clnvyokcv.bgvpowkic.util.uaiwdBuaiwbdaD`
- `com.clnvyokcv.bgvpowkic.ioNWOADnaoidWNaod`

### Services（前 10 个）
- `com.clnvyokcv.bgvpowkic.niNOIAdiowanOI`
- `com.clnvyokcv.bgvpowkic.UIDNwaidobaWIODb`
- `com.clnvyokcv.bgvpowkic.iaoWNDoianwdoIAWND`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://abroad.apilocate.amap.com/mobile/binary`
- `http://apilocate.amap.com/mobile/binary`
- `http://appsupport.qq.com/cgi-bin/qzapps/mapp_addapp.cgi`
- `http://cgi.connect.qq.com/qqconnectopen/openapi/policy_conf`
- `http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&`
- `http://config.`
- `http://d1.sina.com.cn/201806/26/1509004.jpg`
- `http://d5.sina.com.cn/202207/28/1592757_1080-2340.mp4`
- `http://d6.sina.com.cn/202203/15/1588251.jpg`
- `http://d8.sina.com.cn/202203/15/1588224.jpg`
- `http://d8.sina.com.cn/202203/15/1588246.jpg`
- `http://d9.sina.com.cn/202203/15/1588256.jpg`
- `http://dualstack-a.apilocate.amap.com/mobile/binary`
- `http://dualstack-arestapi.amap.com/v3/geocode/regeo`
- `http://fusion.qq.com/cgi-bin/qzapps/unified_jump?appid=%1`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
