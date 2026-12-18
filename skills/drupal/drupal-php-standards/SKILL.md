---
name: drupal-php-standards
description: 'QA rules Drupal code must pass on the first commit: PHPCS, PHPStan level 8, PHPMD, CSpell, Rector and twigcsfixer, run by GrumPHP. Use when writing or changing Drupal PHP code, Twig templates, or PHPUnit tests (kernel, functional, unit), even for a one-line change. To fix QA failures that already exist, use drupal-qa.'
---

# Writing QA-Compliant Drupal Code

GrumPHP runs the project's QA with **zero tolerance**: a single violation from any
task blocks the commit. This skill ensures your code passes on the first attempt.

Four tools check PHP code:

| Tool        | Focus                                | Level                                                        |
| ----------- | ------------------------------------ | ------------------------------------------------------------ |
| **PHPCS**   | Code style and formatting            | Drupal + PreviousNextDrupal + SparkFabrikCS + DrupalPractice |
| **PHPStan** | Static type analysis                 | Level 8 (strictest) with `phpstan-strict-rules`              |
| **PHPMD**   | Code complexity and design           | All rulesets except cleancode                                |
| **CSpell**  | Spelling in identifiers and comments | en-US + Italian dictionary                                   |

GrumPHP also runs twigcsfixer on Twig templates in custom modules and themes,
Rector where the project sets `convention.rector.enabled: true`, and yamllint,
phplint, composer, `git_blacklist` and `git_commit_message`.

## Checklist

Check every item before each commit. The first seven cause most failed first
QA runs.

1. Method names are lowerCamel with no two capitals in a row, test methods included: drop one-letter words and write acronyms as words (`testFailedLoginStopsSync`, `getApiUrl`)
2. Public methods come before protected and private ones: see [Class Structure Ordering](#class-structure-ordering)
3. At most 12 public methods per class besides `get*`, `set*` and `is*`, test methods included: see [Complexity Limits](#complexity-limits)
4. Checks and casts stay out when the PHPDoc type already guarantees them: see entry 13 of `references/phpstan-common-errors.md`
5. Twig templates use the `include()` function with `name: value` arguments: see [Twig Templates](#twig-templates)
6. Concrete kernel and functional test classes carry `#[RunTestsInSeparateProcesses]`: see [Rector](#rector)
7. New words go into `src/drupal/project-dictionary.txt` in the same commit: see [CSpell](#cspell)
8. `declare(strict_types=1);` at the top
9. `use` statements sorted alphabetically
10. Global functions prefixed with `\`: `\count()`, `\array_map()`
11. Trailing commas on multi-line calls, declarations, and arrays
12. Blank line before `return` and `continue`
13. Return type hints on every method
14. `@phpstan-param` / `@phpstan-return` for overridden methods
15. `final` on classes not designed for extension
16. `assert()` for type narrowing
17. Method complexity under 10: extract helpers
18. Debug statements removed: see [Blacklisted Debug Statements](#blacklisted-debug-statements)
19. `static` keyword on closures that don't use `$this`
20. Null-safe operator `?->` where applicable
21. Explicit comparisons (`=== NULL`, `=== ''`, `=== []`) in place of `empty()`
22. Boolean `if` conditions: compare explicitly (`$value !== NULL`)
23. `\in_array($v, $arr, TRUE)`: strict `TRUE` as third parameter
24. `??` or a full ternary with an explicit condition in place of `?:`
25. Array params typed, `array<array-key, mixed>` at minimum
26. `@SuppressWarnings("PHPMD.X")` with double quotes
27. Constructor params forwarded to `parent::__construct()` stay unpromoted

## File Boilerplate

Every PHP file must start with:

```php
<?php

declare(strict_types=1);
```

No space around `=` in the declare statement. This is enforced by
`SlevomatCodingStandard.TypeHints.DeclareStrictTypes`.

## Formatting Rules

### Indentation and Line Length

- 2-space indentation (no tabs)
- Lines should stay under 80 characters where practical

### Trailing Commas

Always use trailing commas in multi-line function calls, declarations, and arrays.
This is enforced by `SlevomatCodingStandard.Functions.RequireTrailingCommaInCall`
and `RequireTrailingCommaInDeclaration`.

```php
// Correct
$this->entityTypeManager->getStorage(
    'node',
);

public function __construct(
    private readonly Connection $database,
    private readonly LoggerInterface $logger,
) {}

$items = [
    'first',
    'second',
];
```

### Blank Line Before return and continue

Always insert a blank line before `return` and `continue` when they follow
a statement. This is the single custom sniff from SparkFabrikCS.

```php
public function process(string $value): string {
    $result = \trim($value);

    return $result;  // blank line above
}
```

No blank line is needed when `return` is the very first statement in a block:

```php
if ($value === NULL) {
    return '';  // first statement — no blank line needed
}
```

### No Blank Line After Opening Brace

```php
public function example(): void {
    $x = 1;  // no blank line between brace and first statement
}
```

### Multi-Line Constructor Signatures

When a constructor exceeds 80 characters, break it across multiple lines
(enforced by `SlevomatCodingStandard.Classes.RequireMultiLineMethodSignature`
with `minLineLength: 80` targeting `__construct`).

### Use Statement Ordering

`use` import statements must be sorted alphabetically.
Enforced by `SlevomatCodingStandard.Namespaces.AlphabeticallySortedUses`.

### Fully Qualified Global Functions

Always prefix global PHP functions with a backslash: `\array_map()`, `\count()`,
`\sprintf()`, `\trim()`, `\is_array()`, `\str_starts_with()`, etc.
Enforced by `SlevomatCodingStandard.Namespaces.FullyQualifiedGlobalFunctions`.

### Null-Safe Operator

Use the null-safe operator `?->` instead of null-check-then-call patterns.
Enforced by `SlevomatCodingStandard.ControlStructures.RequireNullSafeObjectOperator`.

```php
// Wrong
$value = $entity !== NULL ? $entity->label() : NULL;

// Right
$value = $entity?->label();
```

### TRUE, FALSE and NULL must be uppercase

Enforced by `Generic.PHP.UpperCaseConstant.Found`.

```php
// Wrong
if ($value === null) {
    return false;
}
// Right
if ($value === NULL) {
    return FALSE;
}
```

### Static Closures

Closures that don't reference `$this` must be declared `static`.
Enforced by `SlevomatCodingStandard.Functions.StaticClosure`.

```php
// Wrong
$mapped = \array_map(function ($item) {
    return $item->id();
}, $items);

// Right
$mapped = \array_map(static function ($item) {
    return $item->id();
}, $items);
```

## Class Structure Ordering

The project enforces a strict member ordering via
`SlevomatCodingStandard.Classes.ClassStructure`. Every class must arrange
its members in this sequence:

1. **Trait `use` statements**
2. **Enum cases** (if applicable)
3. **Public constants**
4. **Other constants** (protected, private)
5. **Properties** (all visibilities)
6. **Constructor**
7. **PHPUnit setUp / @before methods** (in test classes)
8. **All public methods**
9. **All other methods** (protected, private)
10. **Magic methods** (`__toString`, `__get`, etc.)

Getting this wrong produces a `ClassStructure` error. Typical mistake:
putting a private helper method above a public method.

## Return Type Hints

Return type hints are required on all methods and functions.
Enforced by `SlevomatCodingStandard.TypeHints.ReturnTypeHint`.

## Documentation Rules

The project **disables** most mandatory docblock rules. You do NOT need:

- Class docblocks (`Drupal.Commenting.ClassComment.Missing` is off)
- Function docblocks (`Drupal.Commenting.FunctionComment.Missing` is off)
- File docblocks (`Drupal.Commenting.FileComment.Missing` is off)
- Variable comments (`Drupal.Commenting.VariableComment.Missing` is off)

Add docblocks when they provide genuine value — complex parameters, non-obvious
return types, usage examples. Avoid useless `{@inheritdoc}` comments (flagged
by `SlevomatCodingStandard.Commenting.UselessInheritDocComment`).

When you do write docblocks for methods that **override a parent**, use `@phpstan-param`
and `@phpstan-return` instead of `@param`/`@return` to avoid conflicting with the
parent's documentation. See the PHPStan section for details.

## Blacklisted Debug Statements

The pre-commit hook blocks these patterns via `git_blacklist`:

- `var_dump(...)` / `die(...)` / `dpm(...)` / `error_log(...)`
- `var_export(...)` / `print_r($var)` (though `print_r($var, TRUE)` is allowed)
- `console.log(...)`

Never leave debug statements in committed code.

---

## PHPStan Level 8

PHPStan runs at level 8 with `phpstan-strict-rules`, `phpstan-deprecation-rules`,
and `mglaman/phpstan-drupal`. This means:

- All parameters and return types must be fully typed
- No `mixed` leaking without explicit handling
- Deprecated API usage is flagged
- Drupal-specific patterns (services, hooks, entity API) are understood

### Type Annotations for Inherited Methods

When overriding a method from Drupal core or a contrib base class, use
`@phpstan-param` and `@phpstan-return` rather than plain `@param`/`@return`.
This tells PHPStan the precise types without conflicting with the parent's
docblock.

This is critical for:

- Plugin constructors extending `PluginBase`, `ProcessPluginBase`, etc.
- `create()` factory methods from `ContainerFactoryPluginInterface`
- `getDerivativeDefinitions()` from `DeriverInterface`
- Any overridden method where you need tighter types than the parent declares

```php
/**
 * {@inheritdoc}
 *
 * @phpstan-param array<string, mixed> $configuration
 * @phpstan-param string $plugin_id
 * @phpstan-param mixed $plugin_definition
 */
public function __construct(
    array $configuration,
    $plugin_id,
    $plugin_definition,
    private readonly Connection $database,
) {
    parent::__construct($configuration, $plugin_id, $plugin_definition);
}
```

### Parameter Contravariance

When PHPStan reports `method.childParameterType`, the child method has a more
specific parameter type than the parent. Fix it with `@phpstan-param` using the
parent's broader type:

```php
/**
 * {@inheritdoc}
 *
 * @phpstan-param array<array-key, mixed> $base_plugin_definition
 */
public function getDerivativeDefinitions($base_plugin_definition): array {
```

### Return Type: `static` vs Concrete

When a method returns `new ClassName()` but the parent's return type is `static`,
PHPStan flags `return.type`. Fix by making the class `final` and using the
concrete class name as the return type:

```php
final class MyPlugin extends ProcessPluginBase implements ContainerFactoryPluginInterface {
    public static function create(
        ContainerInterface $container,
        array $configuration,
        $plugin_id,
        $plugin_definition,
    ): MyPlugin {
        return new MyPlugin(
            $configuration,
            $plugin_id,
            $plugin_definition,
            $container->get('database'),
        );
    }
}
```

Use `final` on any class that isn't explicitly designed to be extended. This is
the project convention for leaf services, hook classes, plugins, and handlers.

### Type Narrowing with Assertions

When working with Drupal's loosely-typed APIs, use `assert()` to narrow types
rather than `@phpstan-ignore-next-line`:

```php
$storage = $this->entityTypeManager->getStorage('node');
assert($storage instanceof NodeStorageInterface);
$node = $storage->load($nid);
```

### Null Safety

Always handle nullable returns explicitly:

```php
$statement = $query->execute();
if ($statement === NULL) {
    return [];
}
$results = $statement->fetchAll();
```

### Array Type Annotations

PHPStan level 8 requires specific array types — plain `array` without type
parameters triggers "no value type specified in iterable type array". Always
specify what the array contains:

```php
/** @var array<string, mixed> */
/** @var list<int> */
/** @var array<int, array{id: int, name: string}> */
```

For simple one-dimensional arrays:

```php
/**
 * @phpstan-param array<array-key, string> $items
 */
public function process(array $items): void {
```

For complex nested structures (like Drupal render arrays or form structures),
you can describe the shape precisely:

```php
/**
 * @phpstan-param array{data?: string|array{preview?: string|array{'#access'?: bool}}} $variables
 */
```

Or use the escape hatch when the structure is too complex to describe:

```php
/**
 * @phpstan-param array<array-key, mixed> $variables
 */
```

When you find yourself writing deeply nested array shape annotations, consider
whether a DTO class would be clearer. Classes give you actual type enforcement
rather than just documentation.

### Strict Comparisons and Boolean Conditions

PHPStan strict rules ban several loose PHP patterns:

**No `empty()`** — it's a loose comparison that conflates `null`, `false`, `0`,
`''`, and `[]`. Use explicit checks instead:

```php
// Wrong
if (empty($variable)) {

// Right — check what you actually mean
if ($variable === NULL || $variable === '') {
```

**Only booleans in `if` conditions** — a `mixed` or `string` in an `if` won't
pass. Be explicit:

```php
// Wrong
if ($variables['data']) {

// Right
if (isset($variables['data']) && $variables['data'] !== '') {
```

**`in_array()` requires strict mode** — always pass `true` as the third
parameter. Same for `array_search()`, `array_keys()` with a search value,
and `base64_decode()`:

```php
// Wrong
\in_array($value, $allowed);

// Right
\in_array($value, $allowed, true);
```

**No short ternary (`?:`)** — it uses loose boolean evaluation. Use the null
coalesce operator `??` or a full ternary with an explicit condition:

```php
// Wrong (loose boolean coercion)
$name = $input ?: 'default';

// Right (null coalesce — strict null check)
$name = $input ?? 'default';

// Right (explicit condition when you need non-null, non-empty)
$name = ($input !== '' && $input !== NULL) ? $input : 'default';
```

### Parent Constructor Calls

When extending a class, the child constructor must call `parent::__construct()`.
A common trap with Drupal plugin attributes: if you declare a parameter as
`public readonly` (constructor promotion) and also pass it to the parent, you
get "Readonly property is already assigned." The fix is to drop the promotion
on the parameter that's forwarded to the parent:

```php
// Wrong — $id is promoted AND passed to parent
final class MyAttribute extends AttributeBase {
    public function __construct(
        public readonly string $id,  // promoted to property
        public readonly ?TranslatableMarkup $label,
    ) {
        parent::__construct($id);  // Error: $id already assigned
    }
}

// Right — $id is NOT promoted, just forwarded
final class MyAttribute extends AttributeBase {
    public function __construct(
        string $id,  // plain parameter, not promoted
        public readonly ?TranslatableMarkup $label,
    ) {
        parent::__construct($id);
    }
}
```

### @SuppressWarnings Syntax

When you need `@SuppressWarnings(PHPMD.UnusedFormalParameter)` in a docblock,
always use double quotes around the value. Without quotes, PHPStan parses the
dot as unexpected syntax and reports `phpDoc.parseError`:

```php
// Wrong — causes PHPStan phpDoc.parseError
/**
 * @SuppressWarnings(PHPMD.UnusedFormalParameter)
 */

// Right
/**
 * @SuppressWarnings("PHPMD.UnusedFormalParameter")
 */
```

### Common PHPStan Errors Reference

`references/phpstan-common-errors.md` lists the frequent level 8 and strict
rules errors with their messages and fixes. Open it when a PHPStan error is
unclear.

---

## PHPMD Rules

PHPMD checks code complexity and design. The project uses all rulesets
except `cleancode`, with some customized thresholds.

### Complexity Limits

| Metric                   | Limit         | What it means                      |
| ------------------------ | ------------- | ---------------------------------- |
| Cyclomatic complexity    | 10 (default)  | Max branches/conditions per method |
| NPath complexity         | 200 (default) | Max execution paths per method     |
| Too many fields          | 18            | Max properties per class           |
| Too many public methods  | 12            | (ignoring get/set/is prefixes)     |
| Coupling between objects | 20            | Max unique classes referenced      |
| Number of children       | 25            | Max classes extending this one     |

When a method exceeds a complexity limit, refactor it: extract private helper
methods, return early, add guard clauses.

Test methods count as public methods, so a test class reaches the limit at its
13th `test*` method. Plan the split before writing it: `setUp()` and shared
helpers in an abstract base class, the tests in several concrete classes.

### Naming Rules

Method names need at least 2 characters. Class names have at most 60, not
counting a `Controller`, `Service`, `Interface` or `Manager` suffix. Variable
and parameter names have no length or camelCase rule, so Drupal's snake_case
parameters pass.

### Unused Code

- Unused local variables are flagged, **except** in foreach loops
- Unused private methods and properties are flagged
- Unused formal parameters: use `@SuppressWarnings("PHPMD.UnusedFormalParameter")`
  only when the parameter is required by a hook or interface signature you cannot
  change. This is the one suppression that is routinely acceptable.

---

## CSpell

CSpell checks spelling in identifiers, comments, and string literals of
`.php`, `.module`, `.inc`, `.install` and `.theme` files, outside `tests/`
directories. Minimum word length is 4 characters. Language is en-US with
Italian dictionary.

### Handling Unknown Words

Add every new word CSpell would flag (contrib module names, external field and
product names, acronyms, Italian domain terms) to
`src/drupal/project-dictionary.txt`, one per line, alphabetically sorted, in
the commit that introduces it. The Firestarter dictionary already holds a few
platform words, such as `drush`, `behat` and `langcode`.

---

## Twig Templates

GrumPHP runs twigcsfixer, with its default standard, on templates in custom
modules and themes. Include a template with the `include()` function and write
named arguments as `name: value` (Twig 3.12 and later):

```twig
{{ include('@my_module/progress-bar.html.twig', {percent: percent}, with_context: false) }}
```

`with_context: false` does what the tag's `only` keyword did.

---

## Rector

Projects that set `convention.rector.enabled: true` run Rector with the
drupal-rector deprecation sets. From Drupal 11.4 these require
`#[RunTestsInSeparateProcesses]` on every concrete subclass of `KernelTestBase`
or `BrowserTestBase`: kernel, functional and functional JavaScript tests. Unit
tests and abstract base classes go without it.

```php
use Drupal\KernelTests\KernelTestBase;
use PHPUnit\Framework\Attributes\RunTestsInSeparateProcesses;

#[RunTestsInSeparateProcesses]
final class OrderExportCreateTest extends KernelTestBase {}
```

---

## Project Code Patterns

The project follows specific conventions for different class types. Matching
these patterns ensures consistency and avoids QA issues.

### Hook Classes (Drupal 11 style)

Prefer OOP hooks with `#[Hook]` attributes over procedural `.module` functions.
Hook classes live in `src/Hook/` and are registered as autowired services.

```php
<?php

declare(strict_types=1);

namespace Drupal\my_module\Hook;

use Drupal\Core\Entity\EntityInterface;
use Drupal\Core\Hook\Attribute\Hook;
use Drupal\Core\Session\AccountInterface;
use Drupal\Core\StringTranslation\StringTranslationTrait;

final readonly class NodeHooks {

    use StringTranslationTrait;

    public function __construct(
        private MyServiceInterface $myService,
    ) {}

    #[Hook('entity_access')]
    public function checkAccess(
        EntityInterface $entity,
        string $operation,
        AccountInterface $account,
    ): AccessResultInterface {
        // implementation

        return AccessResult::neutral();
    }

}
```

Key points:

- `final readonly class` when no mutable state
- Constructor promotion with `private readonly`
- One blank line before `return`
- Trailing commas everywhere

### Services and Dependency Injection

All `*.services.yml` files use autowiring:

```yaml
services:
  _defaults:
    autoconfigure: true
    autowire: true

  Drupal\my_module\Hook\NodeHooks: ~

  Drupal\my_module\Infrastructure\Persistence\Repository\NodeRepository: ~
  Drupal\my_module\Entity\NodeRepositoryInterface:
    alias: Drupal\my_module\Infrastructure\Persistence\Repository\NodeRepository
```

For classes that need explicit service wiring (named services, logger channels):

```php
public function __construct(
    #[Autowire(service: 'logger.channel.my_module')]
    private readonly LoggerInterface $logger,
) {}
```

### Migration Process Plugins

```php
<?php

declare(strict_types=1);

namespace Drupal\my_module\Plugin\migrate\process;

use Drupal\Core\Database\Connection;
use Drupal\Core\Plugin\ContainerFactoryPluginInterface;
use Drupal\migrate\Attribute\MigrateProcess;
use Drupal\migrate\MigrateExecutableInterface;
use Drupal\migrate\ProcessPluginBase;
use Drupal\migrate\Row;
use Symfony\Component\DependencyInjection\ContainerInterface;

#[MigrateProcess('my_process')]
final class MyProcess extends ProcessPluginBase implements ContainerFactoryPluginInterface {

    /**
     * @phpstan-param array<string, mixed> $configuration
     * @phpstan-param string $plugin_id
     * @phpstan-param mixed $plugin_definition
     */
    public function __construct(
        array $configuration,
        $plugin_id,
        $plugin_definition,
        private readonly Connection $database,
    ) {
        parent::__construct($configuration, $plugin_id, $plugin_definition);
    }

    /**
     * @phpstan-param array<string, mixed> $configuration
     */
    public static function create(
        ContainerInterface $container,
        array $configuration,
        $plugin_id,
        $plugin_definition,
    ): MyProcess {
        return new MyProcess(
            $configuration,
            $plugin_id,
            $plugin_definition,
            $container->get('database'),
        );
    }

    /**
     * @phpstan-return string|list<array{id: int, revision_id: int}>
     */
    public function transform(
        mixed $value,
        MigrateExecutableInterface $migrate_executable,
        Row $row,
        string $destination_property,
    ): mixed {
        // implementation

        return $value;
    }

}
```

### Symfony Messenger Handlers

```php
<?php

declare(strict_types=1);

namespace Drupal\my_module\Messenger;

use Symfony\Component\DependencyInjection\Attribute\Autowire;
use Symfony\Component\Messenger\Attribute\AsMessageHandler;

#[AsMessageHandler]
final readonly class MyMessageHandler {

    public function __construct(
        #[Autowire(service: 'logger.channel.my_module')]
        private LoggerInterface $logger,
        private MyRepositoryInterface $repository,
    ) {}

    public function __invoke(MyMessage $message): void {
        // implementation
    }

}
```

### Block Plugins

```php
<?php

declare(strict_types=1);

namespace Drupal\my_module\Plugin\Block;

use Drupal\Core\Block\Attribute\Block;
use Drupal\Core\Block\BlockBase;
use Drupal\Core\Plugin\ContainerFactoryPluginInterface;
use Drupal\Core\StringTranslation\TranslatableMarkup;
use Symfony\Component\DependencyInjection\ContainerInterface;

#[Block(
    id: 'my_block',
    admin_label: new TranslatableMarkup('My Block'),
)]
final class MyBlock extends BlockBase implements ContainerFactoryPluginInterface {

    /**
     * @phpstan-param array<string, mixed> $configuration
     * @phpstan-param string $plugin_id
     * @phpstan-param mixed $plugin_definition
     */
    public function __construct(
        array $configuration,
        $plugin_id,
        $plugin_definition,
        private readonly EntityTypeManagerInterface $entityTypeManager,
    ) {
        parent::__construct($configuration, $plugin_id, $plugin_definition);
    }

    /**
     * @phpstan-param array<string, mixed> $configuration
     */
    public static function create(
        ContainerInterface $container,
        array $configuration,
        $plugin_id,
        $plugin_definition,
    ): MyBlock {
        return new MyBlock(
            $configuration,
            $plugin_id,
            $plugin_definition,
            $container->get('entity_type.manager'),
        );
    }

    /**
     * @return array<string, mixed>
     */
    public function build(): array {
        return [
            '#markup' => $this->t('Hello'),
        ];
    }

}
```

### Repository Pattern

The project uses an infrastructure layer with interface aliasing:

```php
<?php

declare(strict_types=1);

namespace Drupal\my_module\Infrastructure\Persistence\Repository;

use Drupal\Core\Entity\EntityTypeManagerInterface;

final readonly class NodeRepository implements NodeRepositoryInterface {

    public function __construct(
        private EntityTypeManagerInterface $entityTypeManager,
    ) {}

    /**
     * @return list<int>
     */
    public function findPublishedByBundle(string $bundle): array {
        $storage = $this->entityTypeManager->getStorage('node');
        $ids = $storage->getQuery()
            ->accessCheck(FALSE)
            ->condition('type', $bundle)
            ->condition('status', 1)
            ->execute();

        return \array_values(\array_map('\intval', $ids));
    }

}
```
