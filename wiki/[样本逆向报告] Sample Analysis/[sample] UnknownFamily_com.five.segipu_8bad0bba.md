---
sha256: 8bad0bba338929b0d492809c221304722b2cc8c7da23c500c2e99a2d059cc36d
family: "UnknownFamily"
package: "com.five.segipu"
app_name: "Abonent."
track: 金融欺诈
source: MalwareBazaar
first_seen: "2026-09-04 09:10:12"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.five.segipu（`8bad0bba3389`）

- **主归属赛道**：金融欺诈
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/8bad0bba338929b0d492809c221304722b2cc8c7da23c500c2e99a2d059cc36d/](https://bazaar.abuse.ch/sample/8bad0bba338929b0d492809c221304722b2cc8c7da23c500c2e99a2d059cc36d/)
- **基础元数据**：文件名 `abonent.apk` | 体积 `8,096,091` B | 标签 `apk, mamont` | 首次捕获 `2026-09-04 09:10:12`
- **包结构与壳层特征**：应用名 `Abonent.` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 9 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.five.segipu.NixokekekokiPass_fdde`
- `com.five.segipu.GugacupulopiGate_e845`
- `com.five.segipu.HucezumateguActivity_6f9e`
- `com.five.segipu.SerumufuxuwuxoPass_edca`

### Services（前 10 个）
- `com.five.segipu.MitizucupelaService_7cae`
- `com.five.segipu.XuzafuyojegeVpn_4dfc`
- `com.five.segipu.ZajuqiyecekekeMonitor_c637`
- `com.five.segipu.DemijiyihaAgent_c6bb`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, pin, otp, install, overlay`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `8bad0bba338929b0d492809c221304722b2cc8c7da23c500c2e99a2d059cc36d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
