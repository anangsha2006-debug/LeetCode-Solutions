import java.util.*;
class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer,Integer> map = new HashMap<>();
        int l=nums.length, n, r;
        for(int i=0;i<l;i++){
            map.put(nums[i],i);  //Elements & indices HashMap created
        }
        for(int i=0;i<l;i++){
            n=nums[i];
            r=target-n;
            if(map.containsKey(r)){
                int ind = map.get(r);
                if(i==ind){
                    continue;
                }else{
                    return new int[]{i,ind};
                }
            }
        }
        return new int[]{};
    }
}