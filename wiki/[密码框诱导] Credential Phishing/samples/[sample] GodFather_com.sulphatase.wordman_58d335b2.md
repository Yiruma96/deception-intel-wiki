---
sha256: 58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3
family: "GodFather"
package: "com.sulphatase.wordman"
app_name: "Müzik İndir"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-02-26 03:01:08"
analyzed_at: 2026-12-03
---

# [样本剖析] GodFather / com.sulphatase.wordman（`58d335b2fd86`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3/](https://bazaar.abuse.ch/sample/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3/)
- **基础元数据**：文件名 `58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk` | 体积 `4,857,283` B | 标签 `apk, GodFather, signed` | 首次捕获 `2025-02-26 03:01:08`
- **包结构与壳层特征**：应用名 `Müzik İndir` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 2 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.sulphatase.wordman.nocuously`
- `com.sulphatase.wordman.facecentered`
- `com.sulphatase.wordman.goldcrest`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, install, overlay, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
