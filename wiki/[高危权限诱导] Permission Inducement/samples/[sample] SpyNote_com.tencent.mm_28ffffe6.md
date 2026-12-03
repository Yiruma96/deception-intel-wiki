---
sha256: 28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec
family: "SpyNote"
package: "com.tencent.mm"
app_name: "NextGen mParivahan"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-19 21:30:06"
analyzed_at: 2026-12-03
---

# [样本剖析] SpyNote / com.tencent.mm（`28ffffe619b6`）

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
