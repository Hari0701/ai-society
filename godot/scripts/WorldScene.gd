extends Node2D

## Attached to the World.tscn root. Wires this scene's UI nodes into the
## World autoload singleton once, on load.

@onready var prompt_label: Label = $UI/PromptLabel
@onready var dialogue_box: Control = $UI/DialogueBox
@onready var dialogue_label: Label = $UI/DialogueBox/DialogueLabel

func _ready() -> void:
	World.register_ui(prompt_label, dialogue_box, dialogue_label)

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		World.hide_prompt()
		$UI/DialogueBox.visible = false
