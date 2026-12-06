---
sha256: 28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec
family: "SpyNote"
package: "com.tencent.mm"
app_name: "NextGen mParivahan"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-19 21:30:06"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\28ffffe619b6ad1f\\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\SpyNote__28ffffe619"
sample_on_disk: true
---

# [样本剖析] SpyNote / com.tencent.mm（`28ffffe619b6`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/28ffffe619b6ad1f/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28ffffe619b6ad1f\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk`)
> - 加密归档包：[28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[SpyNote__28ffffe619](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/SpyNote__28ffffe619) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyNote__28ffffe619`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/](https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/)
- **基础元数据**：文件名 `3d90fc1fc22b1949e542eb6422af7b15.apk` | 体积 `3,623,491` B | 标签 `apk, Spynote` | 首次捕获 `2026-11-19 21:30:06`
- **包结构与壳层特征**：应用名 `NextGen mParivahan` | `minSdk=21` / `targetSdk=29` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 31 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kYlJO67`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6bxqkG55`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6XVLHn31`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6utYfS119`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kaIad128`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CYdNZ140`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6uMxDX120`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6druGV111`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CWhPr69`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6fFmxI93`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6ocDMs94`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6KosYj109`

### Services（前 10 个）
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6dRFVL76`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6nSsAP24`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6icJWw90`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6NVnDQ28`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6zrxWI48`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6yVghL62`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6sltWG132`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6aEgDk72`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6njgBS74`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6eVKQk35`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, wallet, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
