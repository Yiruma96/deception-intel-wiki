---
sha256: 8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4
family: "Cerberus"
package: "com.cave.series"
app_name: "                           "
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-01-16 11:13:34"
analyzed_at: 2026-12-03
---

# [样本剖析] Cerberus / com.cave.series（`8beae1f6b21c`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4/](https://bazaar.abuse.ch/sample/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4/)
- **基础元数据**：文件名 `AndroidGuncelleme.apk` | 体积 `1,935,062` B | 标签 `apk, Cerberus, signed` | 首次捕获 `2025-01-16 11:13:34`
- **包结构与壳层特征**：应用名 `                           ` | `minSdk=25` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 28 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.yjebjvqra.ndkdfujotsm`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.syiilvqdkjsbjw`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.yjebjvqra.jxydznqwrcq`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.yjebjvqra.yvmswzlrnysfrx`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.zfgefrltz`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.yjebjvqra.simwqy`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.rsw.iuaan`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.yjebjvqra.wadp`

### Services（前 10 个）
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.owszjnvi`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.blzgbtnh`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.lako`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.ralkcfehes`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.scnhimbabwxign`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.xtpefgspak`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.iztfugspmy`
- `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.fuacmnhqmbbj`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&`
- `http://javax.xml.XMLConstants/feature/secure-processing`
- `http://mpsapi.amap.com/ws/mps/lyrdata/ugc/`
- `http://restsdk.amap.com`
- `http://restsdk.amap.com/sdk/compliance/params`
- `http://restsdk.amap.com/v3/config/district?`
- `http://restsdk.amap.com/v3/place/around?`
- `http://restsdk.amap.com/v3/place/text?`
- `http://restsdk.amap.com/v4`
- `http://restsdk.amap.com/v4/grasproad/driving?`
- `http://restsdk.amap.com/v4/gridmap?`
- `http://wprd0%d.is.autonavi.com/appmaptile?`
- `https://%sapp.%s`
- `https://%sgcdsdk.%s/install_data/v4.0/`
- `https://%simpression.%s`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, otp, install, overlay, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
