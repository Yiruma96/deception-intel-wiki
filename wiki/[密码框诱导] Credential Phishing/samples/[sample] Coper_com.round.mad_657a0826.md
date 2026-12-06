---
sha256: 657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a
family: "Coper"
package: "com.round.mad"
app_name: "Chrome"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-10-17 21:42:31"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\657a08262d88b166\\657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip"
sample_on_disk: true
---

# [样本剖析] Coper / com.round.mad（`657a08262d88`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/657a08262d88b166/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\657a08262d88b166\657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.apk`)
> - 加密归档包：[657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a/](https://bazaar.abuse.ch/sample/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a/)
- **基础元数据**：文件名 `Chrome.apk` | 体积 `2,514,213` B | 标签 `apk, coper, Octo, signed, TUR` | 首次捕获 `2025-10-17 21:42:31`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.ahead.tdwjlrqtqhhauqf`
- `com.ahead.p062p`
- `com.ahead.tzmjlgjfdqhfc`
- `com.ahead.p045l`
- `com.ahead.p075f`
- `com.ahead.ycpsttrsga`
- `com.ahead.p090h`
- `com.ahead.p075m`
- `com.ahead.p041j`
- `com.ahead.p030x`
- `com.ahead.qwwhvefvya`
- `com.ahead.p086v`

### Services（前 10 个）
- `com.ahead.cwdgimnuifj`
- `com.ahead.p032n`
- `com.ahead.danxjuclvds`
- `com.ahead.LogSrv`
- `com.ahead.gxmctqsouzqgleg`
- `com.ahead.p064q`
- `com.ahead.vjqrcymgvl`
- `com.ahead.p072y`
- `com.ahead.p093e`
- `com.ahead.smbwxmumbvl`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://instagram.com/_u/%s`
- `http://static.hdslb.com/images/transparent.gif`
- `http://voom-reboot-status-api.line-apps-beta.com`
- `http://voom-reboot-status-api.line-apps-rc.com`
- `https://account.bilibili.com/answer/base`
- `https://api-gw.dev.vlognow.me/`
- `https://api-gw.stg.vlognow.me/`
- `https://api-gw.vlognow.me/`
- `https://api.dev.vlognow.me/`
- `https://api.dev.vn.frontrow.com.cn/`
- `https://api.stg.vlognow.me/`
- `https://api.vlognow.me`
- `https://api.vlognow.me/`
- `https://api2.dev.vlognow.me/`
- `https://api2.stg.vlognow.me/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
