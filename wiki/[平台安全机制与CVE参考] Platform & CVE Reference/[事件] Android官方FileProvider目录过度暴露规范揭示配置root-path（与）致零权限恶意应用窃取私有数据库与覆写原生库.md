# [事件] Android官方FileProvider目录过度暴露规范揭示配置root-path（与）致零权限恶意应用窃取私有数据库与覆写原生库

* **攻击类型**：沙箱隔离击穿与文件共享配置不当 · `FileProvider` 错误配置 `<root-path>`、宽泛路径（`.` / `/`）或 `<external-path>` 致任意文件读取与覆写（`OWASP MASVS-STORAGE`）
* **活跃时间与地区**：2024-09（官方规范归档时间） · 全球 · 适用于所有在 XML 路径配置中过度暴露目录或未校验外部 `content` URI 的 Android 应用（官方规范未披露具体发案数或涉案金额）
* **涉事软件与样本**：涉事组件为 Android `FileProvider` 及其 XML 路径配置元素 `<root-path>`、`<external-path>`、`<files-path>`、`<cache-path>`；涉事敏感目标为应用沙箱（app's sandbox）、私有数据库（databases）、应用原生库（native libraries）与 `/sdcard` 目录；涉事授权标志为 `FLAG_GRANT_READ_URI_PERMISSION`；归属分类为 `OWASP MASVS-STORAGE: Storage`；无具体恶意样本包名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主应用错误配置 `FileProvider` 暴露宽泛目录

* **行为序列与强迫交互**：
  1. 开发者在配置 `FileProvider` 的 XML 路径文件时，错误使用 `<root-path>` 元素（该元素直接对应设备根目录 `/`），或在配置中使用 `.`、`/` 等宽泛路径范围，亦或将个人身份信息（PII）等敏感数据通过 `<external-path>` 置于应用容器和系统凭据存储之外。
  2. 上述配置等同于将应用自身沙箱目录与 `/sdcard` 目录向外部暴露，形成了极宽的跨应用攻击面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：攻击者借助暴露的 `content` URI 与过度授权访问沙箱文件

* **行为序列与强迫交互**：
  1. 若宿主应用对外共享 `content` URI 时未按最小权限原则收窄访问模式（例如仅需读权限时未显式限定只授予 `FLAG_GRANT_READ_URI_PERMISSION`，而附带了写权限），或未校验外部传入的 `content` URI 是否指向自身本地文件。
  2. 攻击者即可利用暴露出来的 `FileProvider` 路径映射与 URI 权限，在无需额外敏感权限的情况下直接对宿主沙箱内的文件和目录发起读取或写入操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：窃取私有数据库或覆写原生库触发任意代码执行

* **行为序列与强迫交互**：
  1. 当处于可读暴露状态时，攻击者可直接读取宿主应用存储于私有数据库中的敏感信息，造成敏感数据泄漏（Data Leakage / Exfiltration）。
  2. 当处于可写暴露状态时，攻击者可直接覆写宿主应用沙箱中的文件乃至应用的原生库（Native Libraries），在最坏情况下触发任意代码执行（Arbitrary Code Execution）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危配置与最小权限安全对照（XML）**：
  * **高危特征**：XML 路径配置中包含 `<root-path>`（映射 `/`）、`path="."`、`path="/"`，或未经审查地将含 PII 等敏感文件放在 `<external-path>` 下。
  * **官方推荐最小暴露配置**：使用 `<files-path>` 与 `<cache-path>` 将共享范围严格收窄至仅存放待共享文件的特定子目录，并确保外部 `content` URI 不指向本地敏感文件、只读场景仅授予 `FLAG_GRANT_READ_URI_PERMISSION`：

```xml
<paths>
    <files-path
        name="images"
        path="images/" />
    <files-path
        name="docs"
        path="docs" />
    <cache-path
        name="cache"
        path="net-export/" />
</paths>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Improperly Exposed Directories to FileProvider | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/file-providers)
