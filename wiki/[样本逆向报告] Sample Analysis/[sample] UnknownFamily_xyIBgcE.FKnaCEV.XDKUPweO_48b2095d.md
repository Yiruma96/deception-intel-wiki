---
sha256: 48b2095d9f746bb60ddf126365a9bb9ebaeae36f21dc1b5fa2213eafbdc9f18b
family: "UnknownFamily"
package: "xyIBgcE.FKnaCEV.XDKUPweO"
app_name: "BNL"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-08-27 06:36:42"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / xyIBgcE.FKnaCEV.XDKUPweO（`48b2095d9f74`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/48b2095d9f746bb60ddf126365a9bb9ebaeae36f21dc1b5fa2213eafbdc9f18b/](https://bazaar.abuse.ch/sample/48b2095d9f746bb60ddf126365a9bb9ebaeae36f21dc1b5fa2213eafbdc9f18b/)
- **基础元数据**：文件名 `c43a542d6bd92cad03639c5aa37ea221.apk` | 体积 `2,356,332` B | 标签 `apk, Brokewell, dropper, signed` | 首次捕获 `2026-08-27 06:36:42`
- **包结构与壳层特征**：应用名 `BNL` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 6 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `xyIBgcE.FKnaCEV.XDKUPweO.HIRPQ`

### Services（前 10 个）
- `xyIBgcE.FKnaCEV.XDKUPweO.nIlUk`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `48b2095d9f746bb60ddf126365a9bb9ebaeae36f21dc1b5fa2213eafbdc9f18b.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
