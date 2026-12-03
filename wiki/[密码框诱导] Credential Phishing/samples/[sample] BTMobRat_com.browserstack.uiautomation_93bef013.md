---
sha256: 93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e
family: "BTMobRat"
package: "com.browserstack.uiautomation"
app_name: "сіⲛе тѵ"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:35:19"
analyzed_at: 2026-12-03
---

# [样本剖析] BTMobRat / com.browserstack.uiautomation（`93bef013bd47`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e/](https://bazaar.abuse.ch/sample/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e/)
- **基础元数据**：文件名 `CineTv24_stage1_93bef013bd47.apk` | 体积 `17,076,574` B | 标签 `apk, banker, BR, BTMob, BtmobRAT, RAT, signed` | 首次捕获 `2026-12-02 06:35:19`
- **包结构与壳层特征**：应用名 `сіⲛе тѵ` | `minSdk=25` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 8 项权限）
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.browserstack.uiautomation.MainActivity`

### Services（前 10 个）
- `com.browserstack.uiautomation.TemplateActivity`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, pin, overlay, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
