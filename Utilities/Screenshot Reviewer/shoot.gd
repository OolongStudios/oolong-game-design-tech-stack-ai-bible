extends SceneTree
## Plays a Godot scene off-screen and saves pictures of it. Started by shoot.py, which keeps the
## window out of the way; arguments come after "--":
##   --scene=res://x.tscn --out=<folder> --at=1,3,10 --size=1280x720 --do=jump@1.5,move_right@2:0.8
## The scene runs as the real main scene, because many scenes only start when they are. The window
## stays far off-screen. Time is counted in physics ticks, so every run takes the same moments.

var opt := {"scene": "", "out": "", "at": "1,3,10", "size": "1280x720", "do": ""}


func _initialize() -> void:
	run.call_deferred()


func run() -> void:
	for a in OS.get_cmdline_user_args():
		var kv := a.trim_prefix("--").split("=", true, 1)
		if kv.size() == 2 and opt.has(kv[0]):
			opt[kv[0]] = kv[1]
	if DisplayServer.get_name() == "headless":
		return stop("--headless draws nothing, so there is no picture to save. Run it through shoot.py.")
	if change_scene_to_file(opt.scene) != OK:
		return stop("Could not load " + opt.scene)
	await scene_changed

	# Everything that happens, by tick: [tick, what, action or picture number]
	var plan := []
	var n := 1
	for t in opt.at.split(",", false):
		plan.append([ticks(t), "shot", n])
		n += 1
	for d in opt.do.split(",", false): # action@when or action@when:seconds held
		var part: PackedStringArray = d.split("@")
		if part.size() != 2 or not InputMap.has_action(part[0]):
			return stop("Not an action in this project: " + d)
		var when: PackedStringArray = part[1].split(":")
		var held := float(when[1]) if when.size() > 1 else 0.1
		plan.append([ticks(when[0]), "press", part[0]])
		plan.append([ticks(str(float(when[0]) + held)), "release", part[0]])
	plan.sort_custom(func(a, b): return a[0] < b[0])

	var tick := 0
	for step in plan:
		while tick < step[0]:
			await physics_frame
			tick += 1
		if step[1] == "shot":
			await picture("%02d_%ss.png" % [step[2], snappedf(float(tick) / Engine.physics_ticks_per_second, 0.01)])
		else:
			act(step[2], step[1] == "press")
	quit(0)


func ticks(seconds: String) -> int:
	return maxi(1, roundi(float(seconds) * Engine.physics_ticks_per_second))


## For code that polls Input and for code that waits for _input events.
func act(action: String, down: bool) -> void:
	if down:
		Input.action_press(action)
	else:
		Input.action_release(action)
	var e := InputEventAction.new()
	e.action = action
	e.pressed = down
	Input.parse_input_event(e)


func picture(file: String) -> void:
	# The first frame after a change can still be the old one, so wait for two.
	await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	var path: String = opt.out.path_join(file)
	var image := root.get_texture().get_image()
	if image.save_png(path) != OK:
		return stop("Could not save " + path)
	print("SHOT ", path)
	if "%dx%d" % [image.get_width(), image.get_height()] != opt.size:
		printerr("SHOOT FAILED: %s came out as %dx%d, not %s" % [file, image.get_width(), image.get_height(), opt.size])
	if blank(image):
		printerr("SHOOT FAILED: %s is one flat color, so nothing was drawn" % file)


## True if the picture is all one color.
func blank(image: Image) -> bool:
	image.convert(Image.FORMAT_RGB8)
	var data := image.get_data()
	return data == data.slice(3) + data.slice(0, 3)


func stop(why: String) -> void:
	printerr("SHOOT FAILED: " + why)
	quit(1)
