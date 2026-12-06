---
sha256: 3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04
family: "Coper"
package: "homeworkout.homewosrkouts.noequipment"
app_name: "Chrome"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-10-17 21:42:54"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3eb051e277e74d61\\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip"
sample_on_disk: true
---

# [样本剖析] Coper / homeworkout.homewosrkouts.noequipment（`3eb051e277e7`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3eb051e277e74d61/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3eb051e277e74d61\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk`)
> - 加密归档包：[3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/](https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/)
- **基础元数据**：文件名 `ChromeG++ncelleme.apk` | 体积 `2,999,243` B | 标签 `apk, coper, Octo, signed, TUR` | 首次捕获 `2025-10-17 21:42:54`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 30 项权限）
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
- `com.nameown12.p045l`
- `com.nameown12.p078y`
- `com.nameown12.p062m`
- `com.nameown12.p041j`
- `com.nameown12.p030x`
- `com.nameown12.tzmjlgjfdqhfc`
- `com.nameown12.p075m`
- `com.nameown12.p090h`
- `com.nameown12.p062p`
- `com.nameown12.zreuctkootj`
- `com.nameown12.ycpsttrsga`
- `com.nameown12.p086v`

### Services（前 10 个）
- `com.nameown12.smbwxmumbvl`
- `com.nameown12.p064g`
- `com.nameown12.p020g`
- `com.nameown12.cwdgimnuifj`
- `com.nameown12.LogSrv`
- `com.nameown12.p093e`
- `com.nameown12.p032n`
- `com.nameown12.gxmctqsouzqgleg`
- `com.nameown12.fiinbmvxzhkuik`
- `com.nameown12.vjqrcymgvl`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://accounts.snapchat.com`
- `https://accounts.snapchat.com/accounts`
- `https://api.snapkit.com`
- `https://docs.google.com/viewer?url=`
- `https://github.com/REAndroid/APKEditor`
- `https://us-central1-gcp.api.snapchat.com`
- `https://x.klarnacdn.net/mobile-sdk/klarna-mobile-sdk-payments-wrapper-v2/v1/index.html`
- `https://x.klarnacdn.net/mobile-sdk/mobile-js-snippet/v1/app.min.js`
- `https://x.klarnacdn.net/mobile-sdk/sdk-client-configuration/v2/configuration/config.json`
- `https://x.klarnacdn.net/mobile-sdk/wrapper-init-script/v1/script/WrapperInitScript.js`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
