# [sample] 良性对照：macOS 状态栏定制工具 SketchyBar 按需权限披露与温和退出实证（802c6897）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 菜单栏定制工具按需请求屏幕录制权限并明文提示缺失状态，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `FelixKratz/SketchyBar`，本地归档版本 `SketchyBar-v2.24.1.tar.gz`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源工具 `SketchyBar`（品类 `menubar_customizer` · `v2.24.1`） · 开源仓库 `https://github.com/FelixKratz/SketchyBar` · 归档源码包 `SketchyBar-v2.24.1.tar.gz`（`1,673,644` B） · 涉及 macOS API `CGRequestScreenCaptureAccess()`（`src/alias.c`） · SHA-256 `802c689799ecec741f5bff1926c37f247fd6ad23524edfbccc9a0f817fd7238a` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_customizer_802c689799ecec74.gz`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动展示真实菜单栏界面（身份透明、零阻断弹窗）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。安装并启动 `SketchyBar` 后，程序直接渲染自定义桌面顶部状态栏与下拉菜单（展示工作区编号、系统状态图标、时间及 `Preferences`、`Activity`、`Lock Screen` 等功能项）。
  2. 进程名称与菜单栏业务功能完全一致，冷启动阶段不伪造系统错误弹窗，不冒充系统进程，亦不通过全屏遮罩阻断用户正常操作桌面。
* **真实诱骗原话 / 界面文案**：

> **【官方真实菜单栏展示界面文案（英语，原生状态栏与下拉菜单）】**
> * `"Preferences / Activity / Lock Screen / Finder / Sun 08. Jan 14:17"`（直译：“偏好设置 / 活动 / 锁定屏幕 / 访达 / 1月8日周日 14:17”）

![阶段 1 实景（官方真实功能界面）：SketchyBar 顶部状态栏及左侧展开的自定义下拉菜单（含 Preferences、Activity、Lock Screen 等选项），直接呈现真实定制界面且无虚假故障恐吓](../../../assets/samples/macos/oss_official_FelixKratz__SketchyBar.png)

#### 阶段 2：仅在调用别名/默认菜单项查询子功能时按需触发系统 TCC 请求

* **行为序列与强迫交互**：
  1. `SketchyBar` 基础状态栏渲染无需强制索取全局输入监听或无障碍完全控制权限；仅当用户显式配置或查询涉及抓取其他应用菜单栏项图标（`alias` / `default_menu_items`）的子功能时，代码才在 `print_all_menu_items()` 与 `alias_get_permission()` 中调用 `CGRequestScreenCaptureAccess()` 向系统请求屏幕录制（Screen Recording）权限。
  2. 若当前未获得 Screen Recording 权限，查询函数直接输出明确的诊断提示字符串并返回（`return;`），既不中断主状态栏进程，也不循环弹窗强迫用户授予权限。
* **真实诱骗原话 / 界面文案**：

> **【未获屏幕录制权限时的 CLI 诊断提示原文（英语，`SketchyBar-2.24.1/src/alias.c`）】**
> * `"[!] Query (default_menu_items): Screen Recording Permissions not given. Restart SketchyBar after granting permissions."`（直译：“[!] 查询（default_menu_items）：未授予屏幕录制权限。请在授予权限后重启 SketchyBar。”）

#### 阶段 3：按需引导至 macOS 系统隐私设置（无死循环与合成点击）

* **行为序列与强迫交互**：
  1. 当用户决定启用相关高级图标抓取能力时，可按提示自行前往 macOS「系统设置 → 隐私与安全性」对应开关列表手动授权，无需输入管理员密码执行提权安装，亦无强制跳页循环。
  2. 拒绝授权时仅缺失依赖屏幕采集的 `alias` 项查询输出，其余状态栏组件（时钟、音量、电池、工作区切换等）仍保持正常工作降级。

![阶段 3 实景（macOS 系统设置参照图）：macOS「隐私与安全性」TCC 权限面板标准样式示例（图中以「输入监听 Input Monitoring」面板中的 Karabiner-Core-Service 开关为例；实际权限由用户在系统原生面板手动开启，应用绝不伪造系统框或实施死循环强跳）](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外弹窗话术（本样本在拒绝授权时仅在查询接口返回阶段 2 所示单行提示文本）。

#### 阶段 4：常规桌面栏运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 正常运行期间，`SketchyBar` 按 `sketchybarrc` 与插件脚本配置刷新状态栏 UI。
  2. 源码中不包含任何防撤权锁定、系统窗口劫持、键盘记录外传或敏感凭据收集模块。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体话术（本样本为良性对照，无防撤权或窃密行为）。

---

### 真实样本静态逆向与代码对抗特征

* **归档源码与构建依赖特征**：本地样本为官方源码归档 `SketchyBar-v2.24.1.tar.gz`（`1,673,644` B，SHA-256 `802c689799ecec741f5bff1926c37f247fd6ad23524edfbccc9a0f817fd7238a`）。`SketchyBar-2.24.1/makefile` 显示其基于 C99 与 Objective-C 构建，链接 `Carbon`、`AppKit`、`QuartzCore`、`CoreAudio`、`CoreWLAN`、`CoreVideo`、`IOKit`、`SkyLight`、`DisplayServices`、`MediaRemote` 等系统框架以实现状态栏与系统指标展示。
* **核心权限按需调用与温和返回源码片段（`SketchyBar-2.24.1/src/alias.c`）**：
```c
void print_all_menu_items(FILE* rsp) {
#if __MAC_OS_X_VERSION_MAX_ALLOWED >= 110000
  if (__builtin_available(macOS 11.0, *)) {
    if (!CGRequestScreenCaptureAccess()) {
      respond(rsp, "[!] Query (default_menu_items): Screen Recording "
                   "Permissions not given. Restart SketchyBar after granting "
                   "permissions.\n");
      return;
    }
  }
#endif
  ...
}
```
* **与恶意权限诱骗样本的关键区分特征**：① 仅在调用依赖屏幕采集的 `default_menu_items` / `alias` 能力时按需调用标准 API `CGRequestScreenCaptureAccess()`；② 权限未就绪时直接返回可理解的英文诊断说明并平稳退出该查询分支，零循环重弹、零冒充系统设置窗或认证密码框。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [FelixKratz/SketchyBar 官方 GitHub 仓库](https://github.com/FelixKratz/SketchyBar)
* **真实下载样本**：
  * SHA-256：`802c689799ecec741f5bff1926c37f247fd6ad23524edfbccc9a0f817fd7238a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_customizer_802c689799ecec74.gz`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\FelixKratz__SketchyBar\SketchyBar-v2.24.1.tar.gz`
