---
sha256: 13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56
family: "Coper"
package: "com.garden.iptvv"
app_name: "Tiktok18+"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-03-08 14:32:16"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\13e537945c4c4cd7\\13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip"
sample_on_disk: true
---

# [样本剖析] Coper / com.garden.iptvv（`13e537945c4c`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/13e537945c4c4cd7/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\13e537945c4c4cd7\13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.apk`)
> - 加密归档包：[13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56/](https://bazaar.abuse.ch/sample/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56/)
- **基础元数据**：文件名 `Install-Pro.apk` | 体积 `22,803,149` B | 标签 `apk, Coper, Octo` | 首次捕获 `2025-03-08 14:32:16`
- **包结构与壳层特征**：应用名 `Tiktok18+` | `minSdk=23` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 10 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.garden.iptvv.WebViewActivity`
- `com.garden.iptvv.SettingsActivity`
- `com.garden.iptvv.UpdateActivity`

### Services（前 10 个）
- `com.garden.iptvv.Worker`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
