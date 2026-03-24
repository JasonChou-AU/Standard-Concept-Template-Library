from concept_template import *
from geometry_template import *
from knowledge_utils import *


def lid_affordance(obj, pt):

    def is_affordance(obj, pt):
        if (isinstance(obj, Cylindrical_Lid)):
            _pt = inverse_transformation(pt, obj.position, obj.rotation)

            lid_y_offset = -(obj.outer_size[2] - obj.inner_size[2]) / 2
            _pt_radius = np.linalg.norm(_pt[[0, 2]])

            return (_pt_radius >= obj.inner_size[1] - AFFORDACE_PROXIMITY_THRES and
                    _pt_radius <= obj.outer_size[0] + AFFORDACE_PROXIMITY_THRES and
                    _pt[1] >= -obj.inner_size[2]/2 + lid_y_offset - AFFORDACE_PROXIMITY_THRES and
                    _pt[1] <= obj.outer_size[2]/2 + AFFORDACE_PROXIMITY_THRES)
    
    return is_affordance(obj, pt)

def body_affordance(obj, pt):
    
    def is_affordance(obj, pt):
        if (isinstance(obj, Multilevel_Body)):
            _pt = inverse_transformation(pt, obj.position, obj.rotation)

            target_min_y = 0
            target_max_y = 0
            r_top = 0
            r_bottom = 0
            

            h = obj.level_1_size[1]
            target_min_y = -h / 6
            target_max_y = h / 6

            r_top = obj.level_1_size[2]
            r_bottom = obj.level_1_size[0]


            in_y_range = (_pt[1] >= target_min_y - AFFORDACE_PROXIMITY_THRES and 
                          _pt[1] <= target_max_y + AFFORDACE_PROXIMITY_THRES)
            
            if not in_y_range:
                return False

            h_seg = target_max_y - target_min_y
            alpha = np.clip((_pt[1] - target_min_y) / (h_seg if h_seg != 0 else 1e-6), 0, 1)
        
            current_r_limit = r_bottom + alpha * (r_top - r_bottom)

            _pt_radius = np.linalg.norm(_pt[[0, 2]])
            in_radius = (_pt_radius <= current_r_limit + AFFORDACE_PROXIMITY_THRES)

            return in_radius
            
    return is_affordance(obj, pt)




def part_pose(obj):
    RT = transformation_matrix(obj.position, obj.rotation)
    return RT
