---
sha256: 58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3
family: "GodFather"
package: "com.sulphatase.wordman"
app_name: "Müzik İndir"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-02-26 03:01:08"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\58d335b2fd86126a\\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\GodFather__58d335b2fd"
sample_on_disk: true
---

# [样本剖析] GodFather / com.sulphatase.wordman（`58d335b2fd86`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/58d335b2fd86126a/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58d335b2fd86126a\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk`)
> - 加密归档包：[58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__58d335b2fd](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/GodFather__58d335b2fd) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GodFather__58d335b2fd`)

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
