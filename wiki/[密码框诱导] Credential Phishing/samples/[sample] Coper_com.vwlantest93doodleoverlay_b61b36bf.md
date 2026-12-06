---
sha256: b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0
family: "Coper"
package: "com.vwlantest93doodleoverlay"
app_name: "TikTok18+"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-07-18 14:25:39"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b61b36bfd72e3411\\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip"
sample_on_disk: true
---

# [样本剖析] Coper / com.vwlantest93doodleoverlay（`b61b36bfd72e`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b61b36bfd72e3411/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b61b36bfd72e3411\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk`)
> - 加密归档包：[b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/](https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/)
- **基础元数据**：文件名 `TikTok18+.apk` | 体积 `9,238,861` B | 标签 `apk, Coper, download-playservice-world, Octo, Octo2, signed, TUR` | 首次捕获 `2025-07-18 14:25:39`
- **包结构与壳层特征**：应用名 `TikTok18+` | `minSdk=28` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 25 项权限）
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
- `com.vwlantest93doodleoverlay.xma2axmOd9Y`
- `com.vwlantest93doodleoverlay.tsjwBo`
- `com.vwlantest93doodleoverlay.tviUsHMnG`
- `com.vwlantest93doodleoverlay.lrC8QWRGRUI`
- `com.vwlantest93doodleoverlay.tyqAaa4N`
- `com.vwlantest93doodleoverlay.kwpv2e`
- `com.vwlantest93doodleoverlay.wa4RG9`
- `com.vwlantest93doodleoverlay.hZmxoIX`
- `com.vwlantest93doodleoverlay.wqqA6tVaK4`

### Services（前 10 个）
- `com.vwlantest93doodleoverlay.ztRe6e6`
- `com.vwlantest93doodleoverlay.vjohUKj7J9DP`
- `com.vwlantest93doodleoverlay.bcfnc70CJN`
- `com.vwlantest93doodleoverlay.wxPZqrTA`
- `com.vwlantest93doodleoverlay.zmdo5WAO2xe`
- `com.vwlantest93doodleoverlay.kydo0GP`
- `com.vwlantest93doodleoverlay.pjcR666yYCr`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://%sadrevenue.%s/api/v2/generic/v6.14.1/android?app_id=`
- `https://%sadrevenue.%s/api/v2/log/AdImpression/v6.14.1/android?app_id=`
- `https://%sapp.%s`
- `https://%sars.%s/api/v2/android/validate_subscription?app_id=`
- `https://%sars.%s/api/v2/android/validate_subscription_v2?app_id=`
- `https://%sattr.%s/api/v`
- `https://%scdn-%ssettings.%s/android/v1/%s/settings`
- `https://%scdn-%stestsettings.%s/android/v1/%s/settings`
- `https://%sconversions.%s/api/v`
- `https://%sdlsdk.%s/v1.0/android/`
- `https://%sgcdsdk.%s/install_data/v5.0/`
- `https://%simpression.%s`
- `https://%sinapps.%s/api/v`
- `https://%slaunches.%s/api/v`
- `https://%smonitorsdk.%s/api/remote-debug/v2.0?app_id=`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, wallet, seed, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
