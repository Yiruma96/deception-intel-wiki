# [事件] Apple官方SystemExtensions.NonRemovableSystemExtensions（macOS 15+）MDM规范揭示锁定不可卸载系统扩展的防清除持久化风险

* **攻击类型**：高危权限诱导与持久化对抗 · 社工诱导/攻陷 MDM 后滥用 `SystemExtensions.NonRemovableSystemExtensions` 策略锁定恶意系统扩展防卸载
* **活跃时间与地区**：2026-06（档案收录时间）；适用 `macOS 15.0+`（Sequoia 及后续版本） · 全球；原文未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：Apple 设备管理配置字典 `SystemExtensions.NonRemovableSystemExtensions`（关联对象 `SystemExtensions`、`SystemExtensions.AllowedSystemExtensionTypes`、`SystemExtensions.AllowedSystemExtensions`、`SystemExtensions.NonRemovableFromUISystemExtensions`、`SystemExtensions.RemovableSystemExtensions`）；恶意载体为伪装“网络加速”或“安全过滤”的恶意 macOS 系统扩展（Network Extension / 内容过滤 / 透明代理或监控系统扩展）及恶意/失陷 MDM 描述文件；原文未披露具体在野恶意样本哈希、签名证书/Team ID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借社工诱导或攻陷企业 MDM 获取设备管理权

* **行为序列与强迫交互**：
  1. 在正规企业安全管理中，Apple 在 `macOS 15.0+` 引入 `SystemExtensions.NonRemovableSystemExtensions` MDM 字典，用于在企业场景下防止员工私自卸载 EDR 等安全组件。
  2. 在威胁场景中，攻击者通过社会工程学手段诱骗个人或企业用户安装恶意 MDM 配置描述文件，或通过攻陷企业既有 MDM 管理服务器，取得对 `macOS 15+` 终端的设备管理控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：部署伪装网络加速或安全过滤的恶意系统扩展

* **行为序列与强迫交互**：
  1. 取得设备管理控制权后，攻击者向受控 `macOS 15+` 终端部署伪装为“网络加速”或“安全过滤”工具的恶意系统扩展（System Extension）。
  2. 此类恶意扩展常利用 Network Extension、内容过滤或透明代理等高权限能力，潜伏于系统底层网络与监控链路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 将恶意 macOS 系统扩展伪装为「网络加速」或「安全过滤」组件诱导部署。

#### 阶段 3：下发 NonRemovableSystemExtensions 字典锁死扩展防卸载

* **行为序列与强迫交互**：
  1. 攻击者利用 MDM 下发 `SystemExtensions.NonRemovableSystemExtensions` 策略字典。
  2. 该字典按 Team Identifier（Team ID）映射到对应的 System Extension Bundle Identifier 字符串数组（`[string]`），强制将上述恶意系统扩展标记为“不可移除（non-removable）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：常规卸载禁用失效与长期持久化接管

* **行为序列与强迫交互**：
  1. 当受害者或应急响应人员尝试通过常规界面或用户态指令卸载、禁用该恶意系统扩展时，系统依据 MDM 锁定策略拒绝移除操作。
  2. 恶意透明代理、流量劫持或监控扩展得以长期稳固驻留并接管 `macOS 15+` 终端网络与监控面，大幅抬高清除成本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 MDM 策略字典结构（`SystemExtensions.NonRemovableSystemExtensions`，macOS 15.0+）**：
  * **对象定义**：`object SystemExtensions.NonRemovableSystemExtensions`（属于 Device Management Profile 下的 `SystemExtensions` 载荷）。
  * **属性映射**：`ANY` -> `[string]`（将开发者团队标识符 Team Identifier 映射为不可移除的系统扩展 Bundle Identifier 列表）。
  * **同级关联策略对象**：
    * `SystemExtensions.AllowedSystemExtensionTypes`：按 Team ID 映射允许的系统扩展类型。
    * `SystemExtensions.AllowedSystemExtensions`：按 Team ID 映射允许加载的系统扩展 Bundle ID。
    * `SystemExtensions.NonRemovableFromUISystemExtensions`：按 Team ID 映射禁止从系统 UI 中移除的扩展 Bundle ID。
    * `SystemExtensions.RemovableSystemExtensions`：按 Team ID 映射允许移除的系统扩展 Bundle ID。
  * **对抗风险特征**：在非授权 MDM 或个人设备出现 `NonRemovableSystemExtensions` 字典时，恶意扩展虽以常规用户态扩展形式运行，却能借助系统级 MDM 锁死机制阻断常规卸载路径，形成持久化滞留风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemExtensions.NonRemovableSystemExtensions | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systemextensions/nonremovablesystemextensions-data.dictionary)
