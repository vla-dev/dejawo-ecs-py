from typing import List, Optional, Tuple, Set
from dejawo_engine.ecs import BoxCollider, CircleCollider, Collision, ConvexPolygonCollider, Rigidbody, ScriptComponent, System, Transform, Velocity
from dejawo_engine.utils import Vec3
from dejawo_engine.time import Time


class PhysicsSystem(System):
    def __init__(self, gravity: Vec3 = None, time_scale: float = 1.0, max_delta_time: float = 0.05):
        super().__init__()
        self.set_required_components(Transform, Velocity, Rigidbody)
        self.gravity = gravity if gravity is not None else Vec3(0, 9.81, 0)
        self.time_scale = time_scale 
        self.max_delta_time = max_delta_time 
        self.active_collisions: Set[Tuple[int, int]] = set() 

    def update(self, dt: float):
        dt = min(dt, self.max_delta_time)
        scaled_dt = dt * self.time_scale * Time.time_scale

        for entity in self.get_entities():
            velocity = entity.get_component(Velocity)
            rigidbody = entity.get_component(Rigidbody)

            if rigidbody.is_kinematic:
                continue

            original_velocity = velocity.velocity.copy()

            if rigidbody.use_gravity:
                gravity_force = self.gravity * rigidbody.gravity_scale
                acceleration = gravity_force / rigidbody.mass
                velocity.velocity += acceleration * scaled_dt

            if rigidbody.drag > 0:
                drag_force = velocity.velocity * -rigidbody.drag
                drag_acceleration = drag_force / rigidbody.mass
                velocity.velocity += drag_acceleration * scaled_dt

            if rigidbody.lock_velocity_x:
                velocity.velocity.x = original_velocity.x
            if rigidbody.lock_velocity_y:
                velocity.velocity.y = original_velocity.y
            if rigidbody.lock_velocity_z:
                velocity.velocity.z = original_velocity.z

        for entity in self.get_entities():
            transform = entity.get_component(Transform)
            velocity = entity.get_component(Velocity)
            rigidbody = entity.get_component(Rigidbody)
            original_position = transform.position.copy()
            transform.position += velocity.velocity * scaled_dt

            if rigidbody.lock_position_x:
                transform.position.x = original_position.x
            if rigidbody.lock_position_y:
                transform.position.y = original_position.y
            if rigidbody.lock_position_z:
                transform.position.z = original_position.z

        self._handle_collisions()

    def _handle_collisions(self):
        if not self.world:
            return

        entities_with_colliders = []
        for entity in self.world.entities:
            if not entity.enabled:
                continue

            transform = entity.get_component(Transform)
            if not transform:
                continue

            box_collider = entity.get_component(BoxCollider)
            circle_collider = entity.get_component(CircleCollider)
            polygon_collider = entity.get_component(ConvexPolygonCollider)

            if box_collider or circle_collider or polygon_collider:
                entities_with_colliders.append(entity)

        current_collisions: Set[Tuple[int, int]] = set()

        for i in range(len(entities_with_colliders)):
            for j in range(i + 1, len(entities_with_colliders)):
                entity_a = entities_with_colliders[i]
                entity_b = entities_with_colliders[j]

                collision_info = self._check_collision(entity_a, entity_b)
                if collision_info:
                    collision_pair = (min(id(entity_a), id(entity_b)), max(id(entity_a), id(entity_b)))
                    current_collisions.add(collision_pair)

                    is_new_collision = collision_pair not in self.active_collisions
                    self._resolve_collision(entity_a, entity_b, collision_info)

                    if is_new_collision:
                        self._trigger_collision_callbacks(entity_a, entity_b, collision_info, is_enter=True)
                    else:
                        self._trigger_collision_callbacks(entity_a, entity_b, collision_info, is_enter=False)

        self.active_collisions = current_collisions

    def _check_collision(self, entity_a, entity_b) -> Optional[dict]:
        transform_a = entity_a.get_component(Transform)
        transform_b = entity_b.get_component(Transform)

        box_a = entity_a.get_component(BoxCollider)
        box_b = entity_b.get_component(BoxCollider)
        circle_a = entity_a.get_component(CircleCollider)
        circle_b = entity_b.get_component(CircleCollider)
        poly_a = entity_a.get_component(ConvexPolygonCollider)
        poly_b = entity_b.get_component(ConvexPolygonCollider)

        if poly_a and poly_b:
            return self._check_polygon_collision(transform_a, poly_a, transform_b, poly_b)

        if poly_a and box_b:
            return self._check_polygon_box_collision(transform_a, poly_a, transform_b, box_b)
        if box_a and poly_b:
            result = self._check_polygon_box_collision(transform_b, poly_b, transform_a, box_a)
            if result:
                result['normal'] = result['normal'] * -1
            return result
        
        if poly_a and circle_b:
            return self._check_polygon_circle_collision(transform_a, poly_a, transform_b, circle_b)
        if circle_a and poly_b:
            result = self._check_polygon_circle_collision(transform_b, poly_b, transform_a, circle_a)
            if result:
                result['normal'] = result['normal'] * -1  # Flip normal
            return result

        if box_a and box_b:
            return self._check_aabb_collision(transform_a, box_a, transform_b, box_b)

        if circle_a and circle_b:
            return self._check_circle_collision(transform_a, circle_a, transform_b, circle_b)

        if box_a and circle_b:
            return self._check_box_circle_collision(transform_a, box_a, transform_b, circle_b)

        if circle_a and box_b:
            return self._check_box_circle_collision(transform_b, box_b, transform_a, circle_a)

        return None

    def _check_aabb_collision(self, transform_a: Transform, box_a: BoxCollider,
                             transform_b: Transform, box_b: BoxCollider) -> Optional[dict]:
        pos_a = transform_a.world_position
        pos_b = transform_b.world_position
        scale_a = transform_a.world_scale
        scale_b = transform_b.world_scale

        a_left = pos_a.x + (box_a.offset.x * scale_a.x)
        a_right = a_left + (box_a.width * scale_a.x)
        a_top = pos_a.y + (box_a.offset.y * scale_a.y)
        a_bottom = a_top + (box_a.height * scale_a.y)

        b_left = pos_b.x + (box_b.offset.x * scale_b.x)
        b_right = b_left + (box_b.width * scale_b.x)
        b_top = pos_b.y + (box_b.offset.y * scale_b.y)
        b_bottom = b_top + (box_b.height * scale_b.y)

        if a_right < b_left or a_left > b_right or a_bottom < b_top or a_top > b_bottom:
            return None

        overlap_x = min(a_right - b_left, b_right - a_left)
        overlap_y = min(a_bottom - b_top, b_bottom - a_top)

        if overlap_x < overlap_y:
            normal_x = 1.0 if (a_left + a_right) / 2 < (b_left + b_right) / 2 else -1.0
            return {
                'normal': Vec3(normal_x, 0, 0),
                'penetration': overlap_x
            }
        else:
            normal_y = 1.0 if (a_top + a_bottom) / 2 < (b_top + b_bottom) / 2 else -1.0
            return {
                'normal': Vec3(0, normal_y, 0),
                'penetration': overlap_y
            }

    def _check_circle_collision(self, transform_a: Transform, circle_a: CircleCollider,
                               transform_b: Transform, circle_b: CircleCollider) -> Optional[dict]:
        scale_a = transform_a.world_scale
        scale_b = transform_b.world_scale

        pos_a = transform_a.world_position + Vec3(
            circle_a.offset.x * scale_a.x,
            circle_a.offset.y * scale_a.y,
            circle_a.offset.z * scale_a.z
        )
        pos_b = transform_b.world_position + Vec3(
            circle_b.offset.x * scale_b.x,
            circle_b.offset.y * scale_b.y,
            circle_b.offset.z * scale_b.z
        )

        delta = pos_b - pos_a
        distance_sq = delta.x * delta.x + delta.y * delta.y

        radius_a = circle_a.radius * ((scale_a.x + scale_a.y) / 2)
        radius_b = circle_b.radius * ((scale_b.x + scale_b.y) / 2)
        radius_sum = radius_a + radius_b

        if distance_sq >= radius_sum * radius_sum:
            return None

        distance = distance_sq ** 0.5

        if distance == 0:
            return {
                'normal': Vec3(1, 0, 0),
                'penetration': radius_sum
            }

        return {
            'normal': delta / distance,
            'penetration': radius_sum - distance
        }

    def _check_box_circle_collision(self, transform_box: Transform, box: BoxCollider,
                                    transform_circle: Transform, circle: CircleCollider) -> Optional[dict]:
        box_scale = transform_box.world_scale
        circle_scale = transform_circle.world_scale

        box_pos = transform_box.world_position + Vec3(
            box.offset.x * box_scale.x,
            box.offset.y * box_scale.y,
            box.offset.z * box_scale.z
        )
        circle_pos = transform_circle.world_position + Vec3(
            circle.offset.x * circle_scale.x,
            circle.offset.y * circle_scale.y,
            circle.offset.z * circle_scale.z
        )

        box_width = box.width * box_scale.x
        box_height = box.height * box_scale.y

        circle_radius = circle.radius * ((circle_scale.x + circle_scale.y) / 2)

        closest_x = max(box_pos.x, min(circle_pos.x, box_pos.x + box_width))
        closest_y = max(box_pos.y, min(circle_pos.y, box_pos.y + box_height))
        closest = Vec3(closest_x, closest_y, 0)

        delta = circle_pos - closest
        distance_sq = delta.x * delta.x + delta.y * delta.y

        if distance_sq >= circle_radius * circle_radius:
            return None

        distance = distance_sq ** 0.5

        if distance == 0:

            dx_left = abs(circle_pos.x - box_pos.x)
            dx_right = abs(circle_pos.x - (box_pos.x + box_width))
            dy_top = abs(circle_pos.y - box_pos.y)
            dy_bottom = abs(circle_pos.y - (box_pos.y + box_height))

            min_dist = min(dx_left, dx_right, dy_top, dy_bottom)

            if min_dist == dx_left:
                return {'normal': Vec3(-1, 0, 0), 'penetration': circle_radius + dx_left}
            elif min_dist == dx_right:
                return {'normal': Vec3(1, 0, 0), 'penetration': circle_radius + dx_right}
            elif min_dist == dy_top:
                return {'normal': Vec3(0, -1, 0), 'penetration': circle_radius + dy_top}
            else:
                return {'normal': Vec3(0, 1, 0), 'penetration': circle_radius + dy_bottom}

        return {
            'normal': delta / distance,
            'penetration': circle_radius - distance
        }

    def _resolve_collision(self, entity_a, entity_b, collision_info: dict):
        rigidbody_a = entity_a.get_component(Rigidbody)
        rigidbody_b = entity_b.get_component(Rigidbody)
        velocity_a = entity_a.get_component(Velocity)
        velocity_b = entity_b.get_component(Velocity)
        transform_a = entity_a.get_component(Transform)
        transform_b = entity_b.get_component(Transform)

        normal = collision_info['normal']
        penetration = collision_info['penetration']

        a_responds = rigidbody_a and rigidbody_a.use_collision and not rigidbody_a.is_kinematic
        b_responds = rigidbody_b and rigidbody_b.use_collision and not rigidbody_b.is_kinematic

        if not a_responds and not b_responds:
            return

        if a_responds and b_responds:
            total_mass = rigidbody_a.mass + rigidbody_b.mass
            correction = normal * (penetration / total_mass)

            original_pos_a = transform_a.position.copy()
            original_pos_b = transform_b.position.copy()

            transform_a.position -= correction * rigidbody_b.mass
            transform_b.position += correction * rigidbody_a.mass

            if rigidbody_a.lock_position_x:
                transform_a.position.x = original_pos_a.x
            if rigidbody_a.lock_position_y:
                transform_a.position.y = original_pos_a.y
            if rigidbody_a.lock_position_z:
                transform_a.position.z = original_pos_a.z

            if rigidbody_b.lock_position_x:
                transform_b.position.x = original_pos_b.x
            if rigidbody_b.lock_position_y:
                transform_b.position.y = original_pos_b.y
            if rigidbody_b.lock_position_z:
                transform_b.position.z = original_pos_b.z
        elif a_responds:
            original_pos_a = transform_a.position.copy()
            transform_a.position -= normal * penetration

            if rigidbody_a.lock_position_x:
                transform_a.position.x = original_pos_a.x
            if rigidbody_a.lock_position_y:
                transform_a.position.y = original_pos_a.y
            if rigidbody_a.lock_position_z:
                transform_a.position.z = original_pos_a.z
        else:
            original_pos_b = transform_b.position.copy()
            transform_b.position += normal * penetration

            if rigidbody_b.lock_position_x:
                transform_b.position.x = original_pos_b.x
            if rigidbody_b.lock_position_y:
                transform_b.position.y = original_pos_b.y
            if rigidbody_b.lock_position_z:
                transform_b.position.z = original_pos_b.z

        if velocity_a and velocity_b:
            relative_velocity = velocity_b.velocity - velocity_a.velocity
            velocity_along_normal = relative_velocity.dot(normal)

            if velocity_along_normal > 0:
                return

            bounciness_a = rigidbody_a.bounciness if rigidbody_a else 0
            bounciness_b = rigidbody_b.bounciness if rigidbody_b else 0
            restitution = min(bounciness_a, bounciness_b)

            impulse_scalar = -(1 + restitution) * velocity_along_normal

            if a_responds and b_responds:
                impulse_scalar /= (1 / rigidbody_a.mass + 1 / rigidbody_b.mass)
                impulse = normal * impulse_scalar

                original_vel_a = velocity_a.velocity.copy()
                original_vel_b = velocity_b.velocity.copy()

                velocity_a.velocity -= impulse / rigidbody_a.mass
                velocity_b.velocity += impulse / rigidbody_b.mass

                if rigidbody_a.lock_velocity_x:
                    velocity_a.velocity.x = original_vel_a.x
                if rigidbody_a.lock_velocity_y:
                    velocity_a.velocity.y = original_vel_a.y
                if rigidbody_a.lock_velocity_z:
                    velocity_a.velocity.z = original_vel_a.z

                if rigidbody_b.lock_velocity_x:
                    velocity_b.velocity.x = original_vel_b.x
                if rigidbody_b.lock_velocity_y:
                    velocity_b.velocity.y = original_vel_b.y
                if rigidbody_b.lock_velocity_z:
                    velocity_b.velocity.z = original_vel_b.z
            elif a_responds:
                impulse = normal * impulse_scalar
                original_vel_a = velocity_a.velocity.copy()
                velocity_a.velocity -= impulse / rigidbody_a.mass

                if rigidbody_a.lock_velocity_x:
                    velocity_a.velocity.x = original_vel_a.x
                if rigidbody_a.lock_velocity_y:
                    velocity_a.velocity.y = original_vel_a.y
                if rigidbody_a.lock_velocity_z:
                    velocity_a.velocity.z = original_vel_a.z
            else:
                impulse = normal * impulse_scalar
                original_vel_b = velocity_b.velocity.copy()
                velocity_b.velocity += impulse / rigidbody_b.mass

                if rigidbody_b.lock_velocity_x:
                    velocity_b.velocity.x = original_vel_b.x
                if rigidbody_b.lock_velocity_y:
                    velocity_b.velocity.y = original_vel_b.y
                if rigidbody_b.lock_velocity_z:
                    velocity_b.velocity.z = original_vel_b.z

    def _project_polygon_onto_axis(self, vertices: List[Vec3], axis: Vec3) -> Tuple[float, float]:
        projections = [v.dot(axis) for v in vertices]
        return min(projections), max(projections)

    def _check_polygon_collision(self, transform_a: Transform, poly_a: ConvexPolygonCollider,
                                 transform_b: Transform, poly_b: ConvexPolygonCollider) -> Optional[dict]:
        vertices_a = poly_a.get_world_vertices(transform_a)
        vertices_b = poly_b.get_world_vertices(transform_b)

        normals_a = poly_a.get_normals()
        normals_b = poly_b.get_normals()
        axes = normals_a + normals_b

        min_overlap = float('inf')
        collision_normal = None

        for axis in axes:
            min_a, max_a = self._project_polygon_onto_axis(vertices_a, axis)
            min_b, max_b = self._project_polygon_onto_axis(vertices_b, axis)

            if max_a < min_b or max_b < min_a:
                return None

            overlap = min(max_a - min_b, max_b - min_a)

            if overlap < min_overlap:
                min_overlap = overlap
                collision_normal = axis

                center_a = sum((v for v in vertices_a), Vec3(0, 0, 0)) / len(vertices_a)
                center_b = sum((v for v in vertices_b), Vec3(0, 0, 0)) / len(vertices_b)
                direction = center_b - center_a

                if direction.dot(axis) < 0:
                    collision_normal = axis * -1

        return {
            'normal': collision_normal,
            'penetration': min_overlap
        }

    def _check_polygon_box_collision(self, transform_poly: Transform, poly: ConvexPolygonCollider,
                                     transform_box: Transform, box: BoxCollider) -> Optional[dict]:
        box_pos = transform_box.world_position + box.offset
        box_vertices = [
            box_pos,
            box_pos + Vec3(box.width, 0, 0),
            box_pos + Vec3(box.width, box.height, 0),
            box_pos + Vec3(0, box.height, 0)
        ]

        poly_vertices = poly.get_world_vertices(transform_poly)

        poly_normals = poly.get_normals()
        box_normals = [Vec3(1, 0, 0), Vec3(0, 1, 0)]
        axes = poly_normals + box_normals

        min_overlap = float('inf')
        collision_normal = None

        for axis in axes:
            min_poly, max_poly = self._project_polygon_onto_axis(poly_vertices, axis)
            min_box, max_box = self._project_polygon_onto_axis(box_vertices, axis)

            if max_poly < min_box or max_box < min_poly:
                return None

            overlap = min(max_poly - min_box, max_box - min_poly)

            if overlap < min_overlap:
                min_overlap = overlap
                collision_normal = axis

                center_poly = sum((v for v in poly_vertices), Vec3(0, 0, 0)) / len(poly_vertices)
                center_box = sum((v for v in box_vertices), Vec3(0, 0, 0)) / len(box_vertices)
                direction = center_box - center_poly

                if direction.dot(axis) < 0:
                    collision_normal = axis * -1

        return {
            'normal': collision_normal,
            'penetration': min_overlap
        }

    def _check_polygon_circle_collision(self, transform_poly: Transform, poly: ConvexPolygonCollider,
                                       transform_circle: Transform, circle: CircleCollider) -> Optional[dict]:
        poly_vertices = poly.get_world_vertices(transform_poly)
        circle_pos = transform_circle.world_position + circle.offset

        poly_normals = poly.get_normals()

        center_poly = sum((v for v in poly_vertices), Vec3(0, 0, 0)) / len(poly_vertices)
        circle_axis = circle_pos - center_poly
        circle_axis_length = (circle_axis.x ** 2 + circle_axis.y ** 2) ** 0.5
        if circle_axis_length > 1e-6:
            circle_axis = circle_axis / circle_axis_length
            axes = poly_normals + [circle_axis]
        else:
            axes = poly_normals

        min_overlap = float('inf')
        collision_normal = None

        for axis in axes:
            min_poly, max_poly = self._project_polygon_onto_axis(poly_vertices, axis)

            circle_projection = circle_pos.dot(axis)
            min_circle = circle_projection - circle.radius
            max_circle = circle_projection + circle.radius

            if max_poly < min_circle or max_circle < min_poly:
                return None 

            overlap = min(max_poly - min_circle, max_circle - min_poly)

            if overlap < min_overlap:
                min_overlap = overlap
                collision_normal = axis

                direction = circle_pos - center_poly

                if direction.dot(axis) < 0:
                    collision_normal = axis * -1

        return {
            'normal': collision_normal,
            'penetration': min_overlap
        }

    def _trigger_collision_callbacks(self, entity_a, entity_b, collision_info: dict, is_enter: bool):
        collider_a = (entity_a.get_component(ConvexPolygonCollider) or
                     entity_a.get_component(BoxCollider) or
                     entity_a.get_component(CircleCollider))
        collider_b = (entity_b.get_component(ConvexPolygonCollider) or
                     entity_b.get_component(BoxCollider) or
                     entity_b.get_component(CircleCollider))

        is_trigger = (collider_a and collider_a.is_trigger) or (collider_b and collider_b.is_trigger)

        normal = collision_info.get('normal', Vec3(0, 0, 0))
        magnitude = collision_info.get('penetration', 0.0)

        collision_for_a = Collision(entity=entity_b, magnitude=magnitude, normal=normal)
        collision_for_b = Collision(entity=entity_a, magnitude=magnitude, normal=normal * -1)

        scripts_a = entity_a.get_components(ScriptComponent)
        scripts_b = entity_b.get_components(ScriptComponent)

        for script_a in scripts_a:
            if script_a:
                if is_enter:
                    if is_trigger and script_a.on_trigger_enter:
                        script_a.on_trigger_enter(collision_for_a)
                    elif not is_trigger and script_a.on_collision_enter:
                        script_a.on_collision_enter(collision_for_a)
                else:
                    if is_trigger and script_a.on_trigger_stay:
                        script_a.on_trigger_stay(collision_for_a)
                    elif not is_trigger and script_a.on_collision_stay:
                        script_a.on_collision_stay(collision_for_a)

        for script_b in scripts_b:
            if script_b:
                if is_enter:
    
                    if is_trigger and script_b.on_trigger_enter:
                        script_b.on_trigger_enter(collision_for_b)
                    elif not is_trigger and script_b.on_collision_enter:
                        script_b.on_collision_enter(collision_for_b)
                else:
    
                    if is_trigger and script_b.on_trigger_stay:
                        script_b.on_trigger_stay(collision_for_b)
                    elif not is_trigger and script_b.on_collision_stay:
                        script_b.on_collision_stay(collision_for_b)
