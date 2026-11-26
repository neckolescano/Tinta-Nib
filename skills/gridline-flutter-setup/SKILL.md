---
name: gridline-flutter-setup
description: Creates new Flutter apps and features with a fixed folder structure, state management, routing and lint setup. Use when the user asks to start a new Flutter project, add a feature or screen, or set up an app's architecture.
---

# Gridline: Flutter app setup

Edit the choices below to match how you build apps. Claude follows them exactly.

## Stack
- State: Riverpod (`flutter_riverpod`, code generation with `riverpod_generator`)
- Routing: `go_router`
- Models: `freezed` + `json_serializable`
- Lints: `very_good_analysis`

## New project
```bash
flutter create --org com.example --platforms android,ios,web <app_name>
cd <app_name>
flutter pub add flutter_riverpod riverpod_annotation go_router freezed_annotation json_annotation
flutter pub add -d build_runner riverpod_generator freezed json_serializable very_good_analysis
```
Then create the structure below and run `dart run build_runner build -d`.

## Structure (feature-first)
```
lib/
  main.dart
  app/router.dart
  app/theme.dart
  features/<feature>/
    data/        repositories, API clients
    domain/      models (freezed)
    presentation/ screens, widgets, providers
  shared/        widgets and utils used by 2+ features
```

## New feature checklist
- [ ] Model in `domain/` with `fromJson`
- [ ] Repository in `data/` behind an abstract class, so tests can fake it
- [ ] Provider in `presentation/`
- [ ] Screen + route added to `app/router.dart`
- [ ] Widget test for the screen's loading, error and data states
- [ ] `flutter analyze` passes with no warnings
