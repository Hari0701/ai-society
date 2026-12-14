extends Area2D

## The id the backend knows this NPC by (must match a key in backend/main.py NPCS).
@export var npc_id: String = "mara"

var player_nearby := false

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	body_exited.connect(_on_body_exited)

func _on_body_entered(body: Node2D) -> void:
	if body.name == "Player":
		player_nearby = true
		World.show_prompt("Press E to talk to %s" % npc_id.capitalize())

func _on_body_exited(body: Node2D) -> void:
	if body.name == "Player":
		player_nearby = false
		World.hide_prompt()

func _unhandled_input(event: InputEvent) -> void:
	if player_nearby and event.is_action_pressed("interact"):
		World.talk_to(npc_id)
